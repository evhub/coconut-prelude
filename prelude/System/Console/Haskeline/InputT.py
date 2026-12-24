#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb5c51259

# Compiled with Coconut version 3.4.0-post_dev38
# This file was compiled from ../../../../prelude-source/System/Console/Haskeline/InputT.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""System.Console.Haskeline.InputT: the monad transformer that lines are read in, and where they're read from."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev38', '39', True)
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



import os as _os  #3 (line in Coconut source)
import signal as _signal  #4 (line in Coconut source)
import sys as _sys  #5 (line in Coconut source)
import threading as _threading  #6 (line in Coconut source)
if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #7 (line in Coconut source)

from prelude.base.classes import Monadic  #9 (line in Coconut source)
from prelude.base.classes import asActionOf  #9 (line in Coconut source)
from prelude.base.classes import bind  #9 (line in Coconut source)
from prelude.base.classes import liftIO  #9 (line in Coconut source)
from prelude.base.classes import pure  #9 (line in Coconut source)
from prelude.base.do_notation import do  #10 (line in Coconut source)
from prelude.base.io import IO  #11 (line in Coconut source)
from prelude.base.types import Maybe  #12 (line in Coconut source)
from prelude.base.types import Just  #12 (line in Coconut source)
from prelude.base.types import Nothing  #12 (line in Coconut source)
from prelude.base.types import Unit  #12 (line in Coconut source)
from prelude.base.types import maybe  #12 (line in Coconut source)
from prelude.Control.Monad.Catch import bracket  #13 (line in Coconut source)
from prelude.Control.Monad.Catch import finally_  #13 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import ReaderT  #14 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import mapReaderT  #14 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import runReaderT  #14 (line in Coconut source)
from prelude.Data.IORef import IORef  #15 (line in Coconut source)
from prelude.Data.IORef import newIORef  #15 (line in Coconut source)
from prelude.Data.IORef import readIORef  #15 (line in Coconut source)
from prelude.System.Console.Haskeline.Completion import CompletionFunc  #16 (line in Coconut source)
from prelude.System.Console.Haskeline.Completion import completeFilename  #16 (line in Coconut source)
from prelude.System.Console.Haskeline.History import History  #17 (line in Coconut source)
from prelude.System.Console.Haskeline.History import emptyHistory  #17 (line in Coconut source)
from prelude.System.Console.Haskeline.History import readHistory  #17 (line in Coconut source)
from prelude.System.Console.Haskeline.History import stifleHistory  #17 (line in Coconut source)
from prelude.System.Console.Haskeline.History import writeHistory  #17 (line in Coconut source)
from prelude.System.Console.Haskeline.LineState import Graphemes  #24 (line in Coconut source)
from prelude.System.Console.Haskeline.Prefs import Prefs  #25 (line in Coconut source)
from prelude.System.Console.Haskeline.Prefs import defaultPrefs  #25 (line in Coconut source)
from prelude.System.Console.Haskeline.Prefs import readUserPrefs  #25 (line in Coconut source)
from prelude.System.Console.Haskeline.Term import Interrupt  #26 (line in Coconut source)
from prelude.System.Console.Haskeline.Term import Terminal  #26 (line in Coconut source)
from prelude.System.Console.Haskeline.Term import hasTermios  #26 (line in Coconut source)


class Settings(_coconut.typing.NamedTuple("Settings", [("complete", 'CompletionFunc'), ("historyFile", 'Maybe[str]'), ("autoAddHistory", 'bool')])):  #29 (line in Coconut source)
    """
    data Settings m = Settings {complete :: CompletionFunc m, historyFile :: Maybe FilePath, autoAddHistory :: Bool}
    -- how to complete a word when tab is pressed, where to keep the
    --  history, and whether to add each line that's read to it
    """  #38 (line in Coconut source)


#: defaultSettings :: MonadIO m => Settings m
#: -- which complete the names of files, and don't keep the history
    __slots__ = ()  #29 (line in Coconut source)
    _coconut_is_data = True  #29 (line in Coconut source)
    __match_args__ = ('complete', 'historyFile', 'autoAddHistory')  #29 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #29 (line in Coconut source)
    def __eq__(self, other):  #29 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #29 (line in Coconut source)
    def __hash__(self):  #29 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #29 (line in Coconut source)
    if not TYPE_CHECKING:  #29 (line in Coconut source)
        complete: CompletionFunc  #29 (line in Coconut source)
        historyFile: Maybe[str]  #29 (line in Coconut source)
        autoAddHistory: bool  #29 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #29 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #29 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #29 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #29 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #29 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (complete, historyFile, autoAddHistory,) = _coconut.data_field_getters(3)  #29 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #29 (line in Coconut source)
    def __new__(cls,  #29 (line in Coconut source)
        complete: CompletionFunc,  #30 (line in Coconut source)
        historyFile: Maybe[str]=Nothing(),  #31 (line in Coconut source)
        autoAddHistory: bool=True):  #32 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (complete, historyFile, autoAddHistory))  #29 (line in Coconut source)
    if not TYPE_CHECKING:  #29 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0], 2: __new__.__defaults__[1]}  #29 (line in Coconut source)
        _field_defaults = {"historyFile": __new__.__defaults__[0], "autoAddHistory": __new__.__defaults__[1]}  #29 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('complete', 'historyFile', 'autoAddHistory'))  #29 (line in Coconut source)

defaultSettings = Settings(completeFilename)  #43 (line in Coconut source)


@_coconut_tco  #46 (line in Coconut source)
def setComplete(complete: CompletionFunc, settings: Settings) -> Settings:  #46 (line in Coconut source)
    """
    setComplete :: CompletionFunc m -> Settings m -> Settings m
    """  #49 (line in Coconut source)
    return _coconut_tail_call_of(settings._replace)(complete=complete)  #50 (line in Coconut source)


# Where lines are read from:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setComplete)  #46 (line in Coconut source)


class RunTerm(_coconut.typing.NamedTuple("RunTerm", [("terminal", 'Maybe[Terminal]'), ("source", 'T.Any'), ("target", 'T.Any'), ("closeTerm", 'IO[T.Any]')])):  #56 (line in Coconut source)
    """
    data RunTerm
    -- a terminal, unless the lines come from a file; the files to read
    --  from and write to; and what to do at the end
    """  #66 (line in Coconut source)
    __slots__ = ()  #56 (line in Coconut source)
    _coconut_is_data = True  #56 (line in Coconut source)
    __match_args__ = ('terminal', 'source', 'target', 'closeTerm')  #56 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #56 (line in Coconut source)
    def __eq__(self, other):  #56 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #56 (line in Coconut source)
    def __hash__(self):  #56 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #56 (line in Coconut source)
    if not TYPE_CHECKING:  #56 (line in Coconut source)
        terminal: Maybe[Terminal]  #56 (line in Coconut source)
        source: T.Any  #56 (line in Coconut source)
        target: T.Any  #56 (line in Coconut source)
        closeTerm: IO[T.Any]  #56 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #56 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #56 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #56 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #56 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #56 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (terminal, source, target, closeTerm,) = _coconut.data_field_getters(4)  #56 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #56 (line in Coconut source)

    @_coconut_tco  #67 (line in Coconut source)
    def putStrOut(self, text: str) -> IO[Unit]:  #67 (line in Coconut source)
        return _coconut_tail_call_of(IO)(lambda: self._put(text))  #67 (line in Coconut source)


    def _put(self, text: str) -> Unit:  #69 (line in Coconut source)
        self.target.write(text)  #70 (line in Coconut source)
        self.target.flush()  #71 (line in Coconut source)
        return ()  #72 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('terminal', 'source', 'target', 'closeTerm'))  #72 (line in Coconut source)

class Behavior(_coconut.typing.NamedTuple("Behavior", [("run", 'IO[RunTerm]')])):  #75 (line in Coconut source)
    """
    data Behavior
    -- how to choose between reading keys from a terminal and lines from a file
    """  #79 (line in Coconut source)


    __slots__ = ()  #75 (line in Coconut source)
    _coconut_is_data = True  #75 (line in Coconut source)
    __match_args__ = ('run',)  #75 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #75 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #75 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #75 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #75 (line in Coconut source)
    def __eq__(self, other):  #75 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #75 (line in Coconut source)
    def __hash__(self):  #75 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #75 (line in Coconut source)
    if not TYPE_CHECKING:  #75 (line in Coconut source)
        run: IO[RunTerm]  #75 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #75 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #75 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #75 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #75 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #75 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (run,) = _coconut.data_field_getters(1)  #75 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #75 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('run',))  #75 (line in Coconut source)

def _is_terminal(source: T.Any, term: _coconut.typing.Optional[str]) -> bool:  #82 (line in Coconut source)
    try:  #83 (line in Coconut source)
        return hasTermios and term not in (None, "", "dumb") and source.isatty()  #84 (line in Coconut source)
    except ValueError:  #85 (line in Coconut source)
        return False  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_terminal)  #82 (line in Coconut source)


def _tty(mode: str) -> _coconut.typing.Optional[T.Any]:  #89 (line in Coconut source)
    """The terminal that controls this program, if there's one."""  #90 (line in Coconut source)
    try:  #91 (line in Coconut source)
        return open("/dev/tty", mode, encoding="utf-8")  #92 (line in Coconut source)
    except OSError:  #93 (line in Coconut source)
        return None  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tty)  #89 (line in Coconut source)


def _on_file(source: T.Any, close: IO[T.Any]) -> RunTerm:  #97 (line in Coconut source)
    return RunTerm(  #97 (line in Coconut source)
        Nothing(), source, _sys.stdout, close)  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_on_file)  #97 (line in Coconut source)


def _on_terminal(source: T.Any, target: T.Any, opened: _coconut.typing.Sequence[T.Any]) -> RunTerm:  #102 (line in Coconut source)
    terminal = Terminal(source, target)  #103 (line in Coconut source)

    def close() -> Unit:  #105 (line in Coconut source)
        terminal.close()  #106 (line in Coconut source)
        consume(map(((lambda _coconut_obj: _coconut_obj.close()) if TYPE_CHECKING else _coconut.operator.methodcaller("close")), opened))  #107 (line in Coconut source)
        return ()  #108 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(close, None, lambda: {"Unit": lambda: Unit})  #105 (line in Coconut source)


    return RunTerm(Just(terminal), source, target, IO(close))  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_on_terminal)  #102 (line in Coconut source)


@_coconut_tco  #113 (line in Coconut source)
def _default() -> RunTerm:  #113 (line in Coconut source)
    target = _tty("w") if _is_terminal(_sys.stdin, _os.environ.get("TERM")) else None  #114 (line in Coconut source)
    if target is None:  #117 (line in Coconut source)
        return _coconut_tail_call_of(_on_file)(_sys.stdin, IO(lambda: ()))  #116 (line in Coconut source)
    return _coconut_tail_call_of(_on_terminal)(_sys.stdin, target, [target,])  #118 (line in Coconut source)


#: defaultBehavior :: Behavior
#: -- a terminal, if standard input is one
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_default)  #113 (line in Coconut source)


defaultBehavior = Behavior(IO(_default))  #124 (line in Coconut source)


@_coconut_tco  #127 (line in Coconut source)
def _prefer_term() -> RunTerm:  #127 (line in Coconut source)
    source, target = (  #128 (line in Coconut source)
        (_tty("r"), _tty("w"))  #129 (line in Coconut source)
        if _is_terminal(_sys.stderr, "any") or hasTermios  #130 (line in Coconut source)
        else (None, None))  #131 (line in Coconut source)
    if source is None or target is None or _os.environ.get("TERM", "dumb") == "dumb":  #133 (line in Coconut source)
        return _coconut_tail_call_of(_default)()  #133 (line in Coconut source)
    return _coconut_tail_call_of(_on_terminal)(source, target, [source, target])  #134 (line in Coconut source)


#: preferTerm :: Behavior
#: -- the user's terminal, even if standard input and output aren't one
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_prefer_term)  #127 (line in Coconut source)


preferTerm = Behavior(IO(_prefer_term))  #140 (line in Coconut source)


def useFileHandle(handle: T.Any) -> Behavior:  #143 (line in Coconut source)
    """
    useFileHandle :: Handle -> Behavior
    """  #146 (line in Coconut source)
    return Behavior(IO(lambda: _on_file(handle, IO(lambda: ()))))  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(useFileHandle)  #143 (line in Coconut source)


@_coconut_tco  #150 (line in Coconut source)
def _open(path: str) -> RunTerm:  #150 (line in Coconut source)
    file = open(path, encoding="utf-8")  #151 (line in Coconut source)
    return _coconut_tail_call_of(_on_file)(file, IO(file.close))  #152 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_open)  #150 (line in Coconut source)


def useFile(path: str) -> Behavior:  #155 (line in Coconut source)
    """
    useFile :: FilePath -> Behavior
    """  #158 (line in Coconut source)
    return Behavior(IO(lambda: _open(path)))  #159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(useFile)  #155 (line in Coconut source)


def useTermHandlesWith(term: str, source: T.Any, target: T.Any) -> Behavior:  #162 (line in Coconut source)
    """
    useTermHandlesWith :: String -> Handle -> Handle -> Behavior
    -- useTermHandles, for a type of terminal, such as "xterm"
    """  #166 (line in Coconut source)
    return Behavior(IO(lambda: (  #167 (line in Coconut source)
        _on_terminal(source, target, []) if _is_terminal(source, term)  #168 (line in Coconut source)
        else RunTerm(Nothing(), source, target, IO(lambda: ())))))  #169 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(useTermHandlesWith)  #162 (line in Coconut source)


@_coconut_tco  #173 (line in Coconut source)
def useTermHandles(source: T.Any, target: T.Any) -> Behavior:  #173 (line in Coconut source)
    """
    useTermHandles :: Handle -> Handle -> Behavior
    -- a terminal other than the one that the program was started from
    """  #177 (line in Coconut source)
    return _coconut_tail_call_of(useTermHandlesWith)(_os.environ.get("TERM", ""), source, target)  #178 (line in Coconut source)


# The transformer:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(useTermHandles)  #173 (line in Coconut source)


class Env(_coconut.typing.NamedTuple("Env", [("term", 'RunTerm'), ("history", 'IORef[History]'), ("killRing", 'IORef[T.Tuple[Graphemes, ...]]'), ("prefs", 'Prefs'), ("settings", 'Settings')])):  #184 (line in Coconut source)
    """What an InputT can use."""  #191 (line in Coconut source)


    __slots__ = ()  #184 (line in Coconut source)
    _coconut_is_data = True  #184 (line in Coconut source)
    __match_args__ = ('term', 'history', 'killRing', 'prefs', 'settings')  #184 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #184 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #184 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #184 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #184 (line in Coconut source)
    def __eq__(self, other):  #184 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #184 (line in Coconut source)
    def __hash__(self):  #184 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #184 (line in Coconut source)
    if not TYPE_CHECKING:  #184 (line in Coconut source)
        term: RunTerm  #184 (line in Coconut source)
        history: IORef[History]  #184 (line in Coconut source)
        killRing: IORef[T.Tuple[Graphemes, ...]]  #184 (line in Coconut source)
        prefs: Prefs  #184 (line in Coconut source)
        settings: Settings  #184 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #184 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #184 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #184 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #184 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #184 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (term, history, killRing, prefs, settings,) = _coconut.data_field_getters(5)  #184 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #184 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('term', 'history', 'killRing', 'prefs', 'settings'))  #184 (line in Coconut source)

_coconut_typevar_M_0 = _coconut.typing.TypeVar("_coconut_typevar_M_0", infer_variance=True)  #194 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #194 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #201 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #203 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #207 (line in Coconut source)
if TYPE_CHECKING:  #194 (line in Coconut source)
    class _coconut_data_fields_InputT(_coconut.typing.Tuple['ReaderT'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_M_0, _coconut_typevar_A_0]):  #194 (line in Coconut source)
        __match_args__ = ('reader',)  #194 (line in Coconut source)
        def __new__(cls, reader: 'ReaderT') -> 'InputT[_coconut.typing.Any, _coconut.typing.Any]':  #194 (line in Coconut source)
            raise _coconut.NotImplementedError()  #194 (line in Coconut source)
        @_coconut.property  #194 (line in Coconut source)
        def reader(self) -> 'ReaderT':  #194 (line in Coconut source)
            raise _coconut.NotImplementedError()  #194 (line in Coconut source)
else:  #194 (line in Coconut source)
    class _coconut_data_fields_InputT(_coconut.typing.NamedTuple("InputT", [("reader", 'ReaderT')]), _coconut.typing.Generic[_coconut_typevar_M_0, _coconut_typevar_A_0]):  #194 (line in Coconut source)
        __slots__ = ()  #194 (line in Coconut source)
class InputT(_coconut_data_fields_InputT[_coconut_typevar_M_0, _coconut_typevar_A_0], Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_M_0, _coconut_typevar_A_0]):  #194 (line in Coconut source)
    """
    newtype InputT m a
    -- a Monad, MonadTrans, and MonadIO; get, ask, catch, etc. work in it if
    --  they do in m
    """  #199 (line in Coconut source)
    __slots__ = ()  #194 (line in Coconut source)
    _coconut_is_data = True  #194 (line in Coconut source)
    __match_args__ = ('reader',)  #194 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #194 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #194 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #194 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #194 (line in Coconut source)
    def __eq__(self, other):  #194 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #194 (line in Coconut source)
    def __hash__(self):  #194 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #194 (line in Coconut source)
    if not TYPE_CHECKING:  #194 (line in Coconut source)
        reader: ReaderT  #194 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #194 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #194 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #194 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #194 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (reader,) = _coconut.data_field_getters(1)  #194 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #194 (line in Coconut source)

    @staticmethod  #200 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_0) -> InputT[T.Any, _coconut_typevar_B_0]:  #201 (line in Coconut source)
        return InputT(ReaderT.__pure__(x))  #201 (line in Coconut source)


    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_1]) -> InputT[_coconut_typevar_M_0, _coconut_typevar_B_1]:  #203 (line in Coconut source)
        return InputT(  #203 (line in Coconut source)
            self.reader.__fmap__(func))  #204 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], InputT[_coconut_typevar_M_0, _coconut_typevar_B_2]]) -> InputT[_coconut_typevar_M_0, _coconut_typevar_B_2]:  #207 (line in Coconut source)
        return InputT(  #207 (line in Coconut source)
            self.reader.__bind__(lambda x: asInputT(func(x)).reader))  #208 (line in Coconut source)


    @staticmethod  #211 (line in Coconut source)
    def __fail__(msg: str) -> InputT:  #212 (line in Coconut source)
        return InputT(ReaderT.__fail__(msg))  #212 (line in Coconut source)


    @staticmethod  #214 (line in Coconut source)
    def __lift__(m: T.Any) -> InputT:  #215 (line in Coconut source)
        return InputT(ReaderT.__lift__(m))  #215 (line in Coconut source)


    @staticmethod  #217 (line in Coconut source)
    def __liftIO__(io: T.Any) -> InputT:  #218 (line in Coconut source)
        return InputT(ReaderT.__liftIO__(io))  #218 (line in Coconut source)


    @staticmethod  #220 (line in Coconut source)
    @_coconut_tco  #221 (line in Coconut source)
    def __controlT__(func: T.Any) -> InputT:  #221 (line in Coconut source)
        return _coconut_tail_call_of(inputT)(lambda env: func(_coconut_complex_partial(runWithEnv, {1: env}, 2, ())))  #221 (line in Coconut source)


    @staticmethod  #223 (line in Coconut source)
    @_coconut_tco  #224 (line in Coconut source)
    def __resultT__(state: T.Any) -> Maybe[T.Any]:  #224 (line in Coconut source)
        return _coconut_tail_call_of(Just)(state)  #224 (line in Coconut source)


    @_coconut_tco  #226 (line in Coconut source)
    def __hoist__(self, nat: _coconut.typing.Callable[[T.Any], T.Any]) -> InputT:  #226 (line in Coconut source)
        return _coconut_tail_call_of(mapInputT)(nat, self)  #226 (line in Coconut source)


    def __repr__(self) -> str:  #228 (line in Coconut source)
        return "<InputT>"  #228 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('reader',))  #228 (line in Coconut source)

_nullInputT: InputT = InputT.__pure__(None)  #231 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #231 (line in Coconut source)


@_coconut_tco  #234 (line in Coconut source)
def asInputT(m: T.Any) -> InputT:  #234 (line in Coconut source)
    """
    asInputT :: InputT m a -> InputT m a
    -- resolves placeholders like pure(x), lift(m), and liftIO(io) to InputT
    """  #238 (line in Coconut source)
    return _coconut_tail_call_of((asActionOf))(m, _nullInputT)  #239 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asInputT)  #234 (line in Coconut source)


def inputT(func: _coconut.typing.Callable[[Env], T.Any]) -> InputT:  #242 (line in Coconut source)
    """An InputT from a function of what it can use."""  #243 (line in Coconut source)
    return InputT(ReaderT(func))  #244 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inputT)  #242 (line in Coconut source)


@_coconut_tco  #247 (line in Coconut source)
def runWithEnv(m: T.Any, env: Env) -> T.Any:  #247 (line in Coconut source)
    return _coconut_tail_call_of(runReaderT)(asInputT(m).reader, env)  #247 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runWithEnv)  #247 (line in Coconut source)


@_coconut_tco  #250 (line in Coconut source)
def withRunInBase(inner: _coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], T.Any]], T.Any]) -> InputT:  #250 (line in Coconut source)
    """
    withRunInBase :: Monad m => ((forall a. InputT m a -> m a) -> m b) -> InputT m b
    -- inner gets a function that runs an InputT in the monad under it
    """  #254 (line in Coconut source)
    return _coconut_tail_call_of(InputT.__controlT__)(inner)  #255 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withRunInBase)  #250 (line in Coconut source)


def mapInputT(func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> InputT:  #258 (line in Coconut source)
    """
    mapInputT :: (forall b. m b -> m b) -> InputT m a -> InputT m a
    """  #261 (line in Coconut source)
    return InputT(mapReaderT(func, asInputT(m).reader))  #262 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapInputT)  #258 (line in Coconut source)


@do  #265 (line in Coconut source)
async def _new_env(term: RunTerm, prefs: Prefs, settings: Settings) -> IO[Env]:  #266 (line in Coconut source)
    saved = await maybe(IO.__pure__(emptyHistory), readHistory, settings.historyFile)  #267 (line in Coconut source)
    history = await newIORef(  #268 (line in Coconut source)
        stifleHistory(prefs.maxHistorySize, saved)  #269 (line in Coconut source)
        if settings.historyFile.__toList__()  #270 (line in Coconut source)
        else saved)  #271 (line in Coconut source)
    ring = await newIORef(T.cast(T.Tuple[Graphemes, ...], ()))  #273 (line in Coconut source)
    return pure(Env(term, history, ring, prefs, settings))  #274 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_new_env)  #265 (line in Coconut source)


@_coconut_tco  #277 (line in Coconut source)
def _save_history(env: Env) -> IO[Unit]:  #277 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(  #278 (line in Coconut source)
        IO.__pure__(()),  #279 (line in Coconut source)
        lambda path: readIORef(env.history).__bind__(_coconut_partial(writeHistory, path)),  #280 (line in Coconut source)
        env.settings.historyFile)  #281 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_save_history)  #277 (line in Coconut source)


@_coconut_tco  #285 (line in Coconut source)
def _with_behavior(  #285 (line in Coconut source)
    behavior: Behavior,  #286 (line in Coconut source)
    prefs: _coconut.typing.Callable[[RunTerm], IO[Prefs]],  #287 (line in Coconut source)
    settings: Settings,  #288 (line in Coconut source)
    m: T.Any  #289 (line in Coconut source)
    ) -> T.Any:  #290 (line in Coconut source)
    return _coconut_tail_call_of(bracket)(liftIO(behavior.run), lambda term: liftIO(term.closeTerm), lambda term:  #291 (line in Coconut source)
        ((bind)(liftIO(prefs(term).__bind__(_coconut_complex_partial(_new_env, {0: term, 2: settings}, 3, ()))),  #292 (line in Coconut source)
            (lambda env: finally_(runWithEnv(m, env), liftIO(_save_history(env)))))))  #293 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_behavior)  #285 (line in Coconut source)


@_coconut_tco  #298 (line in Coconut source)
def runInputTBehaviorWithPrefs(  #298 (line in Coconut source)
    behavior: Behavior,  #299 (line in Coconut source)
    prefs: Prefs,  #300 (line in Coconut source)
    settings: Settings,  #301 (line in Coconut source)
    m: T.Any  #302 (line in Coconut source)
    ) -> T.Any:  #303 (line in Coconut source)
    """
    runInputTBehaviorWithPrefs :: (MonadIO m, MonadMask m) => Behavior -> Prefs -> Settings m -> InputT m a -> m a
    """  #306 (line in Coconut source)
    return _coconut_tail_call_of(_with_behavior)(behavior, lambda _: IO.__pure__(prefs), settings, m)  #307 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runInputTBehaviorWithPrefs)  #298 (line in Coconut source)


@_coconut_tco  #310 (line in Coconut source)
def runInputTWithPrefs(prefs: Prefs, settings: Settings, m: T.Any) -> T.Any:  #310 (line in Coconut source)
    """
    runInputTWithPrefs :: (MonadIO m, MonadMask m) => Prefs -> Settings m -> InputT m a -> m a
    """  #313 (line in Coconut source)
    return _coconut_tail_call_of(runInputTBehaviorWithPrefs)(defaultBehavior, prefs, settings, m)  #314 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runInputTWithPrefs)  #310 (line in Coconut source)


@_coconut_tco  #317 (line in Coconut source)
def runInputTBehavior(behavior: Behavior, settings: Settings, m: T.Any) -> T.Any:  #317 (line in Coconut source)
    """
    runInputTBehavior :: (MonadIO m, MonadMask m) => Behavior -> Settings m -> InputT m a -> m a
    """  #320 (line in Coconut source)
    return _coconut_tail_call_of(_with_behavior)(  #321 (line in Coconut source)
        behavior,  #322 (line in Coconut source)
        lambda term: readUserPrefs if (isinstance)(term.terminal, Just) else IO.__pure__(  #323 (line in Coconut source)
            defaultPrefs),  #324 (line in Coconut source)
        settings, m)  #326 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runInputTBehavior)  #317 (line in Coconut source)


@_coconut_tco  #330 (line in Coconut source)
def runInputT(settings: Settings, m: T.Any) -> T.Any:  #330 (line in Coconut source)
    """
    runInputT :: (MonadIO m, MonadMask m) => Settings m -> InputT m a -> m a
    -- read lines from standard input, with the preferences in the user's
    --  file (see Prefs) if it's a terminal
    """  #335 (line in Coconut source)
    return _coconut_tail_call_of(runInputTBehavior)(defaultBehavior, settings, m)  #336 (line in Coconut source)


# Interrupts:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runInputT)  #330 (line in Coconut source)


def _interrupted(signal: int, frame: T.Any) -> None:  #342 (line in Coconut source)
    raise Interrupt()  #343 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_interrupted)  #342 (line in Coconut source)


@_coconut_tco  #346 (line in Coconut source)
def _catching() -> T.Any:  #346 (line in Coconut source)
    """Python only lets the main thread have handlers for signals (and it's the one that gets them)."""  #347 (line in Coconut source)
    if _threading.current_thread() is _threading.main_thread():  #350 (line in Coconut source)
        return _coconut_tail_call_of(_signal.signal)(_signal.SIGINT, _interrupted)  #349 (line in Coconut source)
    return None  #348 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_catching)  #346 (line in Coconut source)


def _stop_catching(before: T.Any) -> Unit:  #355 (line in Coconut source)
    if before is not None:  #356 (line in Coconut source)
        _signal.signal(_signal.SIGINT, before)  #357 (line in Coconut source)
    return ()  #358 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_stop_catching)  #355 (line in Coconut source)


_coconut_typevar_M_1 = _coconut.typing.TypeVar("_coconut_typevar_M_1", infer_variance=True)  #361 (line in Coconut source)
_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #361 (line in Coconut source)

@_coconut_tco  #361 (line in Coconut source)
def withInterrupt(m: InputT[_coconut_typevar_M_1, _coconut_typevar_A_1]) -> InputT[_coconut_typevar_M_1, _coconut_typevar_A_1]:  #361 (line in Coconut source)
    """
    withInterrupt :: (MonadIO m, MonadMask m) => InputT m a -> InputT m a
    -- if control-C is pressed while m runs, it throws an Interrupt
    """  #365 (line in Coconut source)
    return _coconut_tail_call_of(InputT.__controlT__)(lambda run: bracket(  #366 (line in Coconut source)
        liftIO(IO(_catching)),  #367 (line in Coconut source)
        lambda before: liftIO(IO(lambda: _stop_catching(before))),  #368 (line in Coconut source)
        lambda _: run(m)))  #369 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withInterrupt)  #361 (line in Coconut source)


__all__ = [  #373 (line in Coconut source)
    "Settings",  #374 (line in Coconut source)
    "defaultSettings",  #375 (line in Coconut source)
    "setComplete",  #376 (line in Coconut source)
    "RunTerm",  #377 (line in Coconut source)
    "Behavior",  #378 (line in Coconut source)
    "defaultBehavior",  #379 (line in Coconut source)
    "preferTerm",  #380 (line in Coconut source)
    "useFileHandle",  #381 (line in Coconut source)
    "useFile",  #382 (line in Coconut source)
    "useTermHandlesWith",  #383 (line in Coconut source)
    "useTermHandles",  #384 (line in Coconut source)
    "Env",  #385 (line in Coconut source)
    "InputT",  #386 (line in Coconut source)
    "asInputT",  #387 (line in Coconut source)
    "inputT",  #388 (line in Coconut source)
    "runWithEnv",  #389 (line in Coconut source)
    "withRunInBase",  #390 (line in Coconut source)
    "mapInputT",  #391 (line in Coconut source)
    "runInputTBehaviorWithPrefs",  #392 (line in Coconut source)
    "runInputTWithPrefs",  #393 (line in Coconut source)
    "runInputTBehavior",  #394 (line in Coconut source)
    "runInputT",  #395 (line in Coconut source)
    "withInterrupt"]  #396 (line in Coconut source)
