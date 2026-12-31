#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x9180bf3d

# Compiled with Coconut version 3.4.0-post_dev120
# This file was compiled from ../../prelude-source/Turtle/Prelude.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Turtle.Prelude (from the turtle package): the commands of a Unix shell, and
ways to run others.

    stdout(grep(has("err"), input("app.log")))   # print the lines with err in them
    output("out.txt", inproc("sort", ["-u"], input("in.txt")))
    fold(lstree("src") |> findtree$(suffix(".py")), F.length)

What Haskell has for any MonadIO is an IO here, that's also lifted into a
Shell, or any other monad that can do I/O, when it's used in a block of one.
So a script is an IO block, or a Shell block for what to do with each of the
values of some Shell:

    @do
    async def backup() -> Shell[Unit]:
        path = await find(suffix(".txt"), ".")
        await cp(path, path + ".bak")
        return liftIO(printf("copied " + fp % "\\n", path))

    unsafePerformIO(sh(backup()))

Resources, like mktempdir's directory, last until the end of the block (of
a Shell or a Managed), and a command that a Shell of lines is given to gets
them as they're made. When nothing needs any more of a Shell's values, as
after limit or which, it stops there, which stops the commands in it too.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev120', '39', True)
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotated, _coconut_lazy_annotated_method, _coconut_lazy_annotated_in, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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



import datetime as _datetime  #28 (line in Coconut source)
import errno as _errno  #29 (line in Coconut source)
import os as _os  #30 (line in Coconut source)
import shutil as _shutil  #31 (line in Coconut source)
import socket as _socket  #32 (line in Coconut source)
import stat as _stat  #33 (line in Coconut source)
import time as _time  #34 (line in Coconut source)
if TYPE_CHECKING:  #35 (line in Coconut source)
    import typing as T  #35 (line in Coconut source)
else:  #35 (line in Coconut source)
    try:  #35 (line in Coconut source)
        T = _coconut.typing  #35 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #35 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #35 (line in Coconut source)
from collections import deque as _deque  #36 (line in Coconut source)
from fractions import Fraction as _Fraction  #37 (line in Coconut source)

from prelude.base.classes import liftIO  #39 (line in Coconut source)
from prelude.base.classes import pure  #39 (line in Coconut source)
from prelude.base.deriving import deriving  #40 (line in Coconut source)
from prelude.base.deriving import Ord  #40 (line in Coconut source)
from prelude.base.deriving import Read  #40 (line in Coconut source)
from prelude.base.io import IO  #41 (line in Coconut source)
from prelude.base.io import asIO  #41 (line in Coconut source)
from prelude.base.io import unIO  #41 (line in Coconut source)
from prelude.base.windows import is_closed  #42 (line in Coconut source)
from prelude.base.show import show  #43 (line in Coconut source)
from prelude.base.types import Either  #44 (line in Coconut source)
from prelude.base.types import Just  #44 (line in Coconut source)
from prelude.base.types import Left  #44 (line in Coconut source)
from prelude.base.types import Maybe  #44 (line in Coconut source)
from prelude.base.types import Ordering  #44 (line in Coconut source)
from prelude.base.types import Right  #44 (line in Coconut source)
from prelude.base.types import Unit  #44 (line in Coconut source)
from prelude.base.types import nothing  #44 (line in Coconut source)
from prelude.Control.Concurrent import threadDelay as _threadDelay  #45 (line in Coconut source)
from prelude.Control.Concurrent.Async import Async  #46 (line in Coconut source)
from prelude.Control.Concurrent.Async import async_  #46 (line in Coconut source)
from prelude.Control.Concurrent.Async import cancelMany  #46 (line in Coconut source)
from prelude.Control.Concurrent.Async import poll  #46 (line in Coconut source)
from prelude.Control.Concurrent.Async import waitSTM  #46 (line in Coconut source)
from prelude.Control.Concurrent.Async import withAsync  #46 (line in Coconut source)
from prelude.Control.Concurrent.Async import wait as _wait  #54 (line in Coconut source)
from prelude.Control.Concurrent.STM import TMVar  #55 (line in Coconut source)
from prelude.Control.Concurrent.STM import TVar  #55 (line in Coconut source)
from prelude.Control.Concurrent.STM import atomically  #55 (line in Coconut source)
from prelude.Control.Concurrent.STM import newEmptyTMVarIO  #55 (line in Coconut source)
from prelude.Control.Concurrent.STM import newTVarIO  #55 (line in Coconut source)
from prelude.Control.Concurrent.STM import orElse  #55 (line in Coconut source)
from prelude.Control.Concurrent.STM import putTMVar  #55 (line in Coconut source)
from prelude.Control.Concurrent.STM import readTVar  #55 (line in Coconut source)
from prelude.Control.Concurrent.STM import takeTMVar  #55 (line in Coconut source)
from prelude.Control.Concurrent.STM import writeTVar  #55 (line in Coconut source)
from prelude.Control.Concurrent.STM import retry as _retry  #67 (line in Coconut source)
from prelude.Control.Exception import bracket  #68 (line in Coconut source)
from prelude.Control.Exception import finally_  #68 (line in Coconut source)
from prelude.Control.Foldl import Fold  #69 (line in Coconut source)
from prelude.Control.Foldl import genericLength  #69 (line in Coconut source)
from prelude.Control.Foldl import premap  #69 (line in Coconut source)
from prelude.Control.Monad.Managed import Managed  #70 (line in Coconut source)
from prelude.Control.Monad.Managed import managed  #70 (line in Coconut source)
from prelude.Control.Monad.Managed import managed_  #70 (line in Coconut source)
from prelude.Control.Monad.Managed import using  #70 (line in Coconut source)
from prelude.Control.Monad.Managed import with_  #70 (line in Coconut source)
from prelude.Data.Time.Clock import NominalDiffTime  #71 (line in Coconut source)
from prelude.Data.Time.Clock import secondsToNominalDiffTime  #71 (line in Coconut source)
from prelude.System.Exit import ExitCode  #72 (line in Coconut source)
from prelude.System.Exit import ExitFailure  #72 (line in Coconut source)
from prelude.System.Exit import ExitSuccess  #72 (line in Coconut source)
from prelude.System.Exit import exitWith  #72 (line in Coconut source)
from prelude.System.FilePath import combine  #73 (line in Coconut source)
from prelude.System.FilePath import pathSeparators  #73 (line in Coconut source)
from prelude.System.FilePath import takeDirectory  #73 (line in Coconut source)
from prelude.System.IO import AppendMode  #78 (line in Coconut source)
from prelude.System.IO import IOMode  #78 (line in Coconut source)
from prelude.System.IO import ReadMode  #78 (line in Coconut source)
from prelude.System.IO import WriteMode  #78 (line in Coconut source)
from prelude.System.IO import hClose  #78 (line in Coconut source)
from prelude.System.IO import withFile  #78 (line in Coconut source)
from prelude.Data.List import sortBy as _sort_by  #79 (line in Coconut source)
from prelude.Text.Read import reads  #80 (line in Coconut source)
from prelude.Turtle.Format import Format  #81 (line in Coconut source)
from prelude.Turtle.Format import d  #81 (line in Coconut source)
from prelude.Turtle.Format import makeFormat  #81 (line in Coconut source)
from prelude.Turtle.Format import format as _format  #82 (line in Coconut source)
from prelude.Turtle.Internal import readTextFile  #83 (line in Coconut source)
from prelude.Turtle.Internal import writeTextFile  #83 (line in Coconut source)
from prelude.Turtle.Line import Line  #87 (line in Coconut source)
from prelude.Turtle.Line import linesToText  #87 (line in Coconut source)
from prelude.Turtle.Line import textToLines  #87 (line in Coconut source)
from prelude.Turtle.Pattern import Pattern  #88 (line in Coconut source)
from prelude.Turtle.Pattern import _results  #88 (line in Coconut source)
from prelude.Turtle.Pattern import asPattern  #88 (line in Coconut source)
from prelude.Turtle.Pattern import chars  #88 (line in Coconut source)
from prelude.Turtle.Pattern import matches as _matches  #89 (line in Coconut source)
from prelude.Turtle.Shell import Shell  #90 (line in Coconut source)
from prelude.Turtle.Shell import asShell  #90 (line in Coconut source)
from prelude.Turtle.Shell import fold  #90 (line in Coconut source)
from prelude.Turtle.Shell import scanning  #90 (line in Coconut source)
from prelude.Turtle.Shell import select  #90 (line in Coconut source)
from prelude.Turtle.Shell import sh  #90 (line in Coconut source)
import prelude.Control.Foldl as _F  #91 (line in Coconut source)
import prelude.System.Directory as _D  #92 (line in Coconut source)
import prelude.System.Environment as _E  #93 (line in Coconut source)
import prelude.System.IO as _IO  #94 (line in Coconut source)
import prelude.System.IO.Temp as _Temp  #95 (line in Coconut source)
import prelude.System.Process as _P  #96 (line in Coconut source)




#: a Pattern, or a str that stands for itself
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #104 (line in Coconut source)
if TYPE_CHECKING:  #104 (line in Coconut source)
    AsPattern = _coconut.TypeAliasType("AsPattern", '_coconut.typing.Union[Pattern[_coconut_typevar_A_0], str]', type_params=(_coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  #104 (line in Coconut source)
else:  #104 (line in Coconut source)
    AsPattern = _coconut_type_alias('AsPattern', '_coconut.typing.Union[Pattern[_coconut_typevar_A_0], str]', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #104 (line in Coconut source)



_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #107 (line in Coconut source)

@_coconut_tco  #108 (line in Coconut source)
def _io(thunk: _coconut.typing.Callable[[], _coconut_typevar_A_1]) -> IO[_coconut_typevar_A_1]:  #107 (line in Coconut source)
    """What a thunk does, in any monad that can do I/O."""  #108 (line in Coconut source)
    return _coconut_tail_call_of(liftIO)(IO(thunk))  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_io)  #107 (line in Coconut source)


@_coconut_tco  #112 (line in Coconut source)
def _unit(thunk: _coconut.typing.Callable[[], object]) -> IO[Unit]:  #112 (line in Coconut source)
    return _coconut_tail_call_of(_io)(lambda: (thunk(), ())[1])  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unit)  #112 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #115 (line in Coconut source)

@_coconut_tco  #115 (line in Coconut source)
def _any_monad(io: IO[_coconut_typevar_A_2]) -> IO[_coconut_typevar_A_2]:  #115 (line in Coconut source)
    return _coconut_tail_call_of(liftIO)(io)  #115 (line in Coconut source)


# Lines:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_any_monad)  #115 (line in Coconut source)


@_coconut_tco  #121 (line in Coconut source)
def echo(line: Line) -> IO[Unit]:  #121 (line in Coconut source)
    """echo :: MonadIO io => Line -> io ()"""  #122 (line in Coconut source)
    return _coconut_tail_call_of(_unit)(lambda: print(line))  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(echo)  #121 (line in Coconut source)


@_coconut_tco  #126 (line in Coconut source)
def err(line: Line) -> IO[Unit]:  #126 (line in Coconut source)
    """err :: MonadIO io => Line -> io () -- to stderr"""  #127 (line in Coconut source)
    return _coconut_tail_call_of(_any_monad)(_IO.hPutStrLn(_IO.stderr, line))  #128 (line in Coconut source)


#: readline :: MonadIO io => io (Maybe Line) -- from stdin, unless it's at its end
if not TYPE_CHECKING: _coconut_lazy_annotate_def(err)  #126 (line in Coconut source)


readline: IO[Maybe[Line]] = _io(lambda: next((map)(Just, _lines_of(_IO.stdin)), nothing))  #132 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #132 (line in Coconut source)


def _lines_of(handle: T.Any) -> T.Iterator[Line]:  #135 (line in Coconut source)
    return (map)(((lambda _coconut_obj: _coconut_obj.removesuffix("\n")) if TYPE_CHECKING else _coconut.operator.methodcaller("removesuffix", "\n")), iter(handle.readline, ""))  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lines_of)  #135 (line in Coconut source)


@_coconut_tco  #139 (line in Coconut source)
def inhandle(handle: _IO.Handle) -> Shell[Line]:  #139 (line in Coconut source)
    """inhandle :: Handle -> Shell Line -- until its end"""  #140 (line in Coconut source)
    return _coconut_tail_call_of(Shell)(lambda step: all(map(step, _lines_of(handle))))  #141 (line in Coconut source)


#: stdin :: Shell Line
if not TYPE_CHECKING: _coconut_lazy_annotate_def(inhandle)  #139 (line in Coconut source)


stdin: Shell[Line] = inhandle(_IO.stdin)  #145 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #145 (line in Coconut source)


@_coconut_tco  #148 (line in Coconut source)
def input(file: str) -> Shell[Line]:  #148 (line in Coconut source)
    """input :: FilePath -> Shell Line -- the lines of a file"""  #149 (line in Coconut source)
    return _coconut_tail_call_of(asShell(readonly(file)).__bind__)(inhandle)  # type: ignore  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(input)  #148 (line in Coconut source)


@_coconut_tco  #153 (line in Coconut source)
def stdout(s: Shell[Line]) -> IO[Unit]:  #153 (line in Coconut source)
    """stdout :: MonadIO io => Shell Line -> io ()"""  #154 (line in Coconut source)
    return _coconut_tail_call_of(sh)(asShell(s).__bind__(echo))  # type: ignore  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stdout)  #153 (line in Coconut source)


@_coconut_tco  #158 (line in Coconut source)
def stderr(s: Shell[Line]) -> IO[Unit]:  #158 (line in Coconut source)
    """stderr :: MonadIO io => Shell Line -> io ()"""  #159 (line in Coconut source)
    return _coconut_tail_call_of(sh)(asShell(s).__bind__(err))  # type: ignore  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stderr)  #158 (line in Coconut source)


@_coconut_tco  #163 (line in Coconut source)
def outhandle(handle: _IO.Handle, s: Shell[Line]) -> IO[Unit]:  #163 (line in Coconut source)
    """outhandle :: MonadIO io => Handle -> Shell Line -> io ()"""  #164 (line in Coconut source)
    return _coconut_tail_call_of(sh)(asShell(s).__fmap__(lambda line: handle.write(line + "\n")))  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(outhandle)  #163 (line in Coconut source)


@_coconut_tco  #168 (line in Coconut source)
def _writing(mode: IOMode, file: str, s: Shell[Line]) -> IO[Unit]:  #168 (line in Coconut source)
    return _coconut_tail_call_of(_any_monad)(withFile(file, mode, lambda handle: asIO(outhandle(handle, s))))  #169 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_writing)  #168 (line in Coconut source)


@_coconut_tco  #172 (line in Coconut source)
def output(file: str, s: Shell[Line]) -> IO[Unit]:  #172 (line in Coconut source)
    """output :: MonadIO io => FilePath -> Shell Line -> io ()"""  #173 (line in Coconut source)
    return _coconut_tail_call_of(_writing)(WriteMode(), file, s)  #174 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(output)  #172 (line in Coconut source)


@_coconut_tco  #177 (line in Coconut source)
def append(file: str, s: Shell[Line]) -> IO[Unit]:  #177 (line in Coconut source)
    """append :: MonadIO io => FilePath -> Shell Line -> io ()"""  #178 (line in Coconut source)
    return _coconut_tail_call_of(_writing)(AppendMode(), file, s)  #179 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(append)  #177 (line in Coconut source)


@_coconut_tco  #182 (line in Coconut source)
def strict(s: Shell[Line]) -> IO[str]:  #182 (line in Coconut source)
    """strict :: MonadIO io => Shell Line -> io Text -- all of the lines"""  #183 (line in Coconut source)
    return _coconut_tail_call_of(fold(s, _F.list).__fmap__)(linesToText)  #184 (line in Coconut source)


# The environment:


#: arguments :: MonadIO io => io [Text]
if not TYPE_CHECKING: _coconut_lazy_annotate_def(strict)  #182 (line in Coconut source)


arguments: IO[_coconut.typing.Sequence[str]] = _any_monad(_E.getArgs)  #191 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #191 (line in Coconut source)


@_coconut_tco  #194 (line in Coconut source)
def export(name: str, value: str) -> IO[Unit]:  #194 (line in Coconut source)
    """export :: MonadIO io => Text -> Text -> io ()"""  #195 (line in Coconut source)
    return _coconut_tail_call_of(_any_monad)(_E.setEnv(name, value))  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(export)  #194 (line in Coconut source)


@_coconut_tco  #199 (line in Coconut source)
def unset(name: str) -> IO[Unit]:  #199 (line in Coconut source)
    """unset :: MonadIO io => Text -> io ()"""  #200 (line in Coconut source)
    return _coconut_tail_call_of(_any_monad)(_E.unsetEnv(name))  #201 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unset)  #199 (line in Coconut source)


@_coconut_tco  #204 (line in Coconut source)
def need(name: str) -> IO[Maybe[str]]:  #204 (line in Coconut source)
    """need :: MonadIO io => Text -> io (Maybe Text)"""  #205 (line in Coconut source)
    return _coconut_tail_call_of(_any_monad)(_E.lookupEnv(name))  #206 (line in Coconut source)


#: env :: MonadIO io => io [(Text, Text)]
if not TYPE_CHECKING: _coconut_lazy_annotate_def(need)  #204 (line in Coconut source)


env: IO[T.List[(_coconut.typing.Tuple[str, str])]] = _any_monad(_E.getEnvironment)  #210 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #210 (line in Coconut source)

#: hostname :: MonadIO io => io Text
hostname: IO[str] = _io(_socket.gethostname)  #213 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #213 (line in Coconut source)


# Directories:


@_coconut_tco  #219 (line in Coconut source)
def cd(path: str) -> IO[Unit]:  #219 (line in Coconut source)
    """cd :: MonadIO io => FilePath -> io ()"""  #220 (line in Coconut source)
    return _coconut_tail_call_of(_any_monad)(_D.setCurrentDirectory(path))  #221 (line in Coconut source)


#: pwd :: MonadIO io => io FilePath
if not TYPE_CHECKING: _coconut_lazy_annotate_def(cd)  #219 (line in Coconut source)


pwd: IO[str] = _any_monad(_D.getCurrentDirectory)  #225 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #225 (line in Coconut source)

#: home :: MonadIO io => io FilePath
home: IO[str] = _any_monad(_D.getHomeDirectory)  #228 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #228 (line in Coconut source)


@_coconut_tco  #231 (line in Coconut source)
def pushd(path: str) -> Managed[Unit]:  #231 (line in Coconut source)
    """pushd :: MonadManaged managed => FilePath -> managed () -- cd, for the rest of the block"""  #232 (line in Coconut source)
    return _coconut_tail_call_of(using)(  #233 (line in Coconut source)
        managed_(  #234 (line in Coconut source)
            lambda rest: asIO(pwd).__bind__(  #235 (line in Coconut source)
                lambda here: bracket(asIO(cd(path)), lambda _: asIO(cd(here)), lambda _: rest))))  #236 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pushd)  #231 (line in Coconut source)


@_coconut_tco  #242 (line in Coconut source)
def readlink(path: str) -> IO[str]:  #242 (line in Coconut source)
    """readlink :: MonadIO io => FilePath -> io FilePath"""  #243 (line in Coconut source)
    return _coconut_tail_call_of(_any_monad)(_D.getSymbolicLinkTarget(path))  #244 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readlink)  #242 (line in Coconut source)


@_coconut_tco  #247 (line in Coconut source)
def realpath(path: str) -> IO[str]:  #247 (line in Coconut source)
    """realpath :: MonadIO io => FilePath -> io FilePath"""  #248 (line in Coconut source)
    return _coconut_tail_call_of(_any_monad)(_D.canonicalizePath(path))  #249 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(realpath)  #247 (line in Coconut source)


def _children(path: str) -> T.List[str]:  #252 (line in Coconut source)
    if _os.access(path, _os.R_OK):  #253 (line in Coconut source)
        return [combine(path, name) for name in _os.listdir(path)]  #254 (line in Coconut source)
    # (it's an error if there's nothing there)
    _os.stat(path)  #256 (line in Coconut source)
    return []  #257 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_children)  #252 (line in Coconut source)


@_coconut_tco  #260 (line in Coconut source)
def ls(path: str) -> Shell[str]:  #260 (line in Coconut source)
    """ls :: FilePath -> Shell FilePath -- everything in a directory, except . and .."""  #261 (line in Coconut source)
    return _coconut_tail_call_of(Shell)(lambda step: all(map(step, _children(path))))  #262 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ls)  #260 (line in Coconut source)


def _descending(path: str, enter: _coconut.typing.Callable[[int, str], bool], depth: int=1) -> _coconut.typing.Iterable[(_coconut.typing.Tuple[int, str])]:  #265 (line in Coconut source)
    """What's in a directory, each before what's in it, with how deep it is."""  #266 (line in Coconut source)
    return (  #267 (line in Coconut source)
        found  #268 (line in Coconut source)
        for child in _children(path)  #269 (line in Coconut source)
        for found in _coconut_flatten(_coconut.next(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: ((depth, child),), lambda: (  #270 (line in Coconut source)
            _descending(child, enter, depth + 1)  #271 (line in Coconut source)
            if _os.path.isdir(child) and enter(depth, child)  #272 (line in Coconut source)
            else ()))) for child in (child,))))  #273 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_descending)  #265 (line in Coconut source)


@_coconut_tco  #278 (line in Coconut source)
def lstree(path: str) -> Shell[str]:  #278 (line in Coconut source)
    """lstree :: FilePath -> Shell FilePath -- everything under a directory"""  #279 (line in Coconut source)
    return _coconut_tail_call_of(lsif)(lambda _: IO.__pure__(True), path)  #280 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lstree)  #278 (line in Coconut source)


@_coconut_tco  #283 (line in Coconut source)
def lsif(pred: _coconut.typing.Callable[[str], IO[bool]], path: str) -> Shell[str]:  #283 (line in Coconut source)
    """lsif :: (FilePath -> IO Bool) -> FilePath -> Shell FilePath -- entering only some directories"""  #284 (line in Coconut source)
    return _coconut_tail_call_of(Shell)(  #285 (line in Coconut source)
        lambda step: all(  #286 (line in Coconut source)
            map(  #287 (line in Coconut source)
                step,  #288 (line in Coconut source)
                (child for _, child in _descending(path, lambda _, dir_: unIO(pred(dir_)))))))  #289 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lsif)  #283 (line in Coconut source)


@_coconut_tco  #295 (line in Coconut source)
def lsdepth(least: int, most: int, path: str) -> Shell[str]:  #295 (line in Coconut source)
    """lsdepth :: Int -> Int -> FilePath -> Shell FilePath -- what's this deep (1 is in the directory itself)"""  #296 (line in Coconut source)
    return _coconut_tail_call_of(Shell)(lambda step: all(map(step, (  #297 (line in Coconut source)
        child  #298 (line in Coconut source)
        for depth, child in _descending(path, lambda depth, _: depth < most)  #299 (line in Coconut source)
        if least <= depth <= most))))  #300 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lsdepth)  #295 (line in Coconut source)


@_coconut_tco  #304 (line in Coconut source)
def find(p: AsPattern[T.Any], path: str) -> Shell[str]:  #304 (line in Coconut source)
    """find :: Pattern a -> FilePath -> Shell FilePath -- everything under it that matches, without following links"""  #305 (line in Coconut source)
    return _coconut_tail_call_of(findtree)(p, lsif(isNotSymbolicLink, path))  #306 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(find)  #304 (line in Coconut source)


@_coconut_tco  #309 (line in Coconut source)
def findtree(p: AsPattern[T.Any], paths: Shell[str]) -> Shell[str]:  #309 (line in Coconut source)
    """findtree :: Pattern a -> Shell FilePath -> Shell FilePath"""  #310 (line in Coconut source)
    return _coconut_tail_call_of(_filtered)(_coconut_partial(_matches, p), paths)  #311 (line in Coconut source)


# Files:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findtree)  #309 (line in Coconut source)


def _move(source: str, target: str) -> (_coconut.typing.Tuple[()]):  #317 (line in Coconut source)
    try:  #318 (line in Coconut source)
        _os.replace(source, target)  #319 (line in Coconut source)
    except OSError as err_:  #320 (line in Coconut source)
        # (it can't be moved to another file system)
        if err_.errno != _errno.EXDEV:  #322 (line in Coconut source)
            raise  #323 (line in Coconut source)
        _shutil.copy(source, target)  #324 (line in Coconut source)
        _os.remove(source)  #325 (line in Coconut source)
    return ()  #326 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_move)  #317 (line in Coconut source)


@_coconut_tco  #329 (line in Coconut source)
def mv(source: str, target: str) -> IO[Unit]:  #329 (line in Coconut source)
    """mv :: MonadIO io => FilePath -> FilePath -> io ()"""  #330 (line in Coconut source)
    return _coconut_tail_call_of(_io)(lambda: _move(source, target))  #331 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mv)  #329 (line in Coconut source)


@_coconut_tco  #334 (line in Coconut source)
def mkdir(path: str) -> IO[Unit]:  #334 (line in Coconut source)
    """mkdir :: MonadIO io => FilePath -> io ()"""  #335 (line in Coconut source)
    return _coconut_tail_call_of(_any_monad)(_D.createDirectory(path))  #336 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkdir)  #334 (line in Coconut source)


@_coconut_tco  #339 (line in Coconut source)
def mktree(path: str) -> IO[Unit]:  #339 (line in Coconut source)
    """mktree :: MonadIO io => FilePath -> io () -- with the directories that it's in"""  #340 (line in Coconut source)
    return _coconut_tail_call_of(_any_monad)(_D.createDirectoryIfMissing(True, path))  #341 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mktree)  #339 (line in Coconut source)


@_coconut_tco  #344 (line in Coconut source)
def cp(source: str, target: str) -> IO[Unit]:  #344 (line in Coconut source)
    """cp :: MonadIO io => FilePath -> FilePath -> io ()"""  #345 (line in Coconut source)
    return _coconut_tail_call_of(_any_monad)(_D.copyFile(source, target))  #346 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cp)  #344 (line in Coconut source)


@_coconut_tco  #349 (line in Coconut source)
def symlink(target: str, link: str) -> IO[Unit]:  #349 (line in Coconut source)
    """symlink :: MonadIO io => FilePath -> FilePath -> io ()"""  #350 (line in Coconut source)
    return _coconut_tail_call_of(_unit)(lambda: _os.symlink(target, link))  #351 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(symlink)  #349 (line in Coconut source)


@_coconut_tco  #354 (line in Coconut source)
def isNotSymbolicLink(path: str) -> IO[bool]:  #354 (line in Coconut source)
    """isNotSymbolicLink :: MonadIO io => FilePath -> io Bool"""  #355 (line in Coconut source)
    return _coconut_tail_call_of(_io)(lambda: not isSymbolicLink(_os.lstat(path)))  #356 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isNotSymbolicLink)  #354 (line in Coconut source)


@_coconut_tco  #359 (line in Coconut source)
def _copy_all(  #359 (line in Coconut source)
    found: Shell[str],  #360 (line in Coconut source)
    source: str,  #361 (line in Coconut source)
    target: str,  #362 (line in Coconut source)
    copy: _coconut.typing.Callable[[str, str], object]  #363 (line in Coconut source)
    ) -> IO[Unit]:  #364 (line in Coconut source)
    """Copies what's found under one directory to the same places in another."""  #365 (line in Coconut source)
    start = source.rstrip(pathSeparators)  #366 (line in Coconut source)

    def each(old: str) -> (_coconut.typing.Tuple[()]):  #368 (line in Coconut source)
        # (what's found is source, as it's written, and then a separator and the rest)
        rest = old[len(start):]  #370 (line in Coconut source)
        if old.startswith(start) and rest.startswith(tuple(pathSeparators)):  #371 (line in Coconut source)
            new = combine(target, rest.lstrip(pathSeparators))  #372 (line in Coconut source)
            is_dir = _os.path.isdir(old) and not (  #373 (line in Coconut source)
                copy is _copy_or_link and _os.path.islink(old))  #374 (line in Coconut source)
            _os.makedirs(new if is_dir else takeDirectory(new), exist_ok=True)  #376 (line in Coconut source)
            if not is_dir:  #377 (line in Coconut source)
                copy(old, new)  #378 (line in Coconut source)
        return ()  #379 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(each, None, lambda: {"str": lambda: str, "_coconut": lambda: _coconut})  #368 (line in Coconut source)


    return _coconut_tail_call_of(sh)(found.__fmap__(each))  #381 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_copy_all)  #359 (line in Coconut source)


@_coconut_tco  #384 (line in Coconut source)
def _copy_or_link(old: str, new: str) -> object:  #384 (line in Coconut source)
    if _os.path.islink(old):  #386 (line in Coconut source)
        return _coconut_tail_call_of(_os.symlink)(_os.readlink(old), new, target_is_directory=_os.path.isdir(old))  #385 (line in Coconut source)
    return _coconut_tail_call_of(_shutil.copy)(old, new)  #387 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_copy_or_link)  #384 (line in Coconut source)


@_coconut_tco  #391 (line in Coconut source)
def cptree(source: str, target: str) -> IO[Unit]:  #391 (line in Coconut source)
    """cptree :: MonadIO io => FilePath -> FilePath -> io () -- all of a directory, whose links stay links"""  #392 (line in Coconut source)
    return _coconut_tail_call_of(_copy_all)(lsif(isNotSymbolicLink, source), source, target, _copy_or_link)  #393 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cptree)  #391 (line in Coconut source)


@_coconut_tco  #396 (line in Coconut source)
def cptreeL(source: str, target: str) -> IO[Unit]:  #396 (line in Coconut source)
    """cptreeL :: MonadIO io => FilePath -> FilePath -> io () -- all of a directory, copying what links are to"""  #397 (line in Coconut source)
    return _coconut_tail_call_of(_copy_all)(lstree(source), source, target, _shutil.copy)  #398 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cptreeL)  #396 (line in Coconut source)


@_coconut_tco  #401 (line in Coconut source)
def rm(path: str) -> IO[Unit]:  #401 (line in Coconut source)
    """rm :: MonadIO io => FilePath -> io ()"""  #402 (line in Coconut source)
    return _coconut_tail_call_of(_any_monad)(_D.removeFile(path))  #403 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rm)  #401 (line in Coconut source)


@_coconut_tco  #406 (line in Coconut source)
def rmdir(path: str) -> IO[Unit]:  #406 (line in Coconut source)
    """rmdir :: MonadIO io => FilePath -> io () -- an empty directory"""  #407 (line in Coconut source)
    return _coconut_tail_call_of(_any_monad)(_D.removeDirectory(path))  #408 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rmdir)  #406 (line in Coconut source)


@_coconut_tco  #411 (line in Coconut source)
def rmtree(path: str) -> IO[Unit]:  #411 (line in Coconut source)
    """rmtree :: MonadIO io => FilePath -> io () -- and everything in it (but not what's linked to)"""  #412 (line in Coconut source)
    return _coconut_tail_call_of(_unit)(  #413 (line in Coconut source)
        lambda: _shutil.rmtree(path) if isDirectory(_os.lstat(path)) else _os.remove(path))  #414 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rmtree)  #411 (line in Coconut source)


@_coconut_tco  #418 (line in Coconut source)
def testfile(path: str) -> IO[bool]:  #418 (line in Coconut source)
    """testfile :: MonadIO io => FilePath -> io Bool"""  #419 (line in Coconut source)
    return _coconut_tail_call_of(_any_monad)(_D.doesFileExist(path))  #420 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(testfile)  #418 (line in Coconut source)


@_coconut_tco  #423 (line in Coconut source)
def testdir(path: str) -> IO[bool]:  #423 (line in Coconut source)
    """testdir :: MonadIO io => FilePath -> io Bool"""  #424 (line in Coconut source)
    return _coconut_tail_call_of(_any_monad)(_D.doesDirectoryExist(path))  #425 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(testdir)  #423 (line in Coconut source)


@_coconut_tco  #428 (line in Coconut source)
def testpath(path: str) -> IO[bool]:  #428 (line in Coconut source)
    """testpath :: MonadIO io => FilePath -> io Bool -- whether there's either there"""  #429 (line in Coconut source)
    return _coconut_tail_call_of(_io)(lambda: _os.path.exists(path))  #430 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(testpath)  #428 (line in Coconut source)


@_coconut_tco  #433 (line in Coconut source)
def touch(path: str) -> IO[Unit]:  #433 (line in Coconut source)
    """touch :: MonadIO io => FilePath -> io ()"""  #434 (line in Coconut source)
    return _coconut_tail_call_of(_unit)(lambda: _os.utime(path) if _os.path.isfile(path) else open(path, "w").close())  #435 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(touch)  #433 (line in Coconut source)


@_coconut_tco  #438 (line in Coconut source)
def _opened(mode: IOMode, path: str) -> Managed[_IO.Handle]:  #438 (line in Coconut source)
    return _coconut_tail_call_of(using)(  #438 (line in Coconut source)
        managed(lambda use: withFile(path, mode, use)))  #439 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_opened)  #438 (line in Coconut source)


@_coconut_tco  #443 (line in Coconut source)
def readonly(path: str) -> Managed[_IO.Handle]:  #443 (line in Coconut source)
    """readonly :: MonadManaged managed => FilePath -> managed Handle"""  #444 (line in Coconut source)
    return _coconut_tail_call_of(_opened)(ReadMode(), path)  #445 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readonly)  #443 (line in Coconut source)


@_coconut_tco  #448 (line in Coconut source)
def writeonly(path: str) -> Managed[_IO.Handle]:  #448 (line in Coconut source)
    """writeonly :: MonadManaged managed => FilePath -> managed Handle"""  #449 (line in Coconut source)
    return _coconut_tail_call_of(_opened)(WriteMode(), path)  #450 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeonly)  #448 (line in Coconut source)


@_coconut_tco  #453 (line in Coconut source)
def appendonly(path: str) -> Managed[_IO.Handle]:  #453 (line in Coconut source)
    """appendonly :: MonadManaged managed => FilePath -> managed Handle"""  #454 (line in Coconut source)
    return _coconut_tail_call_of(_opened)(AppendMode(), path)  #455 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(appendonly)  #453 (line in Coconut source)


@_coconut_tco  #458 (line in Coconut source)
def mktempdir(directory: str, prefix: str) -> Managed[str]:  #458 (line in Coconut source)
    """mktempdir :: MonadManaged managed => FilePath -> Text -> managed FilePath -- removed after the block"""  #459 (line in Coconut source)
    return _coconut_tail_call_of(using)(managed(lambda use: _Temp.withTempDirectory(directory, prefix, use)))  #460 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mktempdir)  #458 (line in Coconut source)


@_coconut_tco  #463 (line in Coconut source)
def mktemp(directory: str, prefix: str) -> Managed[(_coconut.typing.Tuple[str, _IO.Handle])]:  #463 (line in Coconut source)
    """mktemp :: MonadManaged managed => FilePath -> Text -> managed (FilePath, Handle)"""  #464 (line in Coconut source)
    return _coconut_tail_call_of(using)(  #465 (line in Coconut source)
        managed(  #466 (line in Coconut source)
            lambda use: _Temp.withTempFile(  #467 (line in Coconut source)
                directory, prefix, lambda path, handle: use((path, handle)))))  #468 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mktemp)  #463 (line in Coconut source)


@_coconut_tco  #474 (line in Coconut source)
def mktempfile(directory: str, prefix: str) -> Managed[str]:  #474 (line in Coconut source)
    """mktempfile :: MonadManaged managed => FilePath -> Text -> managed FilePath"""  #475 (line in Coconut source)
    return _coconut_tail_call_of(using)(  #476 (line in Coconut source)
        managed(  #477 (line in Coconut source)
            lambda use: _Temp.withTempFile(  #478 (line in Coconut source)
                directory,  #479 (line in Coconut source)
                prefix,  #480 (line in Coconut source)
                lambda path, handle: (IO.__bind__)(hClose(handle), (lambda _: use(path))))))  #481 (line in Coconut source)


# Permissions:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mktempfile)  #474 (line in Coconut source)


@deriving(Ord, Read)  #490 (line in Coconut source)
class Permissions(_coconut.NamedTuple("Permissions", [("can_read", 'bool'), ("can_write", 'bool'), ("can_execute", 'bool')])):  #491 (line in Coconut source)
    """
    data Permissions = Permissions {_readable, _writable, _executable :: Bool}
    -- the owner's permissions, where a directory that's executable can be entered
    """  #499 (line in Coconut source)


    __slots__ = ()  #491 (line in Coconut source)
    _coconut_is_data = True  #491 (line in Coconut source)
    __match_args__ = ('can_read', 'can_write', 'can_execute')  #491 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #491 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #491 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #491 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #491 (line in Coconut source)
    def __eq__(self, other):  #491 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #491 (line in Coconut source)
    def __hash__(self):  #491 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #491 (line in Coconut source)
    if not TYPE_CHECKING:  #491 (line in Coconut source)
        can_read: bool  #491 (line in Coconut source)
        can_write: bool  #491 (line in Coconut source)
        can_execute: bool  #491 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #491 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #491 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #491 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #491 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #491 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (can_read, can_write, can_execute,) = _coconut.data_field_getters(3)  #491 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #491 (line in Coconut source)
    def __new__(cls,  #491 (line in Coconut source)
        can_read: bool=False,  #492 (line in Coconut source)
        can_write: bool=False,  #493 (line in Coconut source)
        can_execute: bool=False):  #494 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (can_read, can_write, can_execute))  #491 (line in Coconut source)
    if not TYPE_CHECKING:  #491 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2]}  #491 (line in Coconut source)
        _field_defaults = {"can_read": __new__.__defaults__[0], "can_write": __new__.__defaults__[1], "can_execute": __new__.__defaults__[2]}  #491 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('can_read', 'can_write', 'can_execute'))  #491 (line in Coconut source)

@_coconut_tco  #502 (line in Coconut source)
def _from_system(p: _D.Permissions) -> Permissions:  #502 (line in Coconut source)
    return _coconut_tail_call_of(Permissions)(  #502 (line in Coconut source)
        _D.readable(p), _D.writable(p), _D.executable(p) or _D.searchable(p))  #503 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_system)  #502 (line in Coconut source)


@_coconut_tco  #507 (line in Coconut source)
def _to_system(p: Permissions) -> _D.Permissions:  #507 (line in Coconut source)
    return _coconut_tail_call_of((_D.setOwnerExecutable))(p.can_execute,  #511 (line in Coconut source)
        (_D.setOwnerWritable)(p.can_write,  #510 (line in Coconut source)
        (_D.setOwnerReadable)(p.can_read,  #509 (line in Coconut source)
        _D.emptyPermissions)))  #508 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_to_system)  #507 (line in Coconut source)


def _change_mode(change: _coconut.typing.Callable[[Permissions], Permissions], path: str) -> Permissions:  #515 (line in Coconut source)
    before = unIO(getmod(path))  #516 (line in Coconut source)
    after = change(before)  #517 (line in Coconut source)
    if after != before:  #518 (line in Coconut source)
        unIO(setmod(after, path))  #519 (line in Coconut source)
    return after  #520 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_change_mode)  #515 (line in Coconut source)


@_coconut_tco  #523 (line in Coconut source)
def chmod(change: _coconut.typing.Callable[[Permissions], Permissions], path: str) -> IO[Permissions]:  #523 (line in Coconut source)
    """chmod :: MonadIO io => (Permissions -> Permissions) -> FilePath -> io Permissions -- as in chmod(rwx, path)"""  #524 (line in Coconut source)
    return _coconut_tail_call_of(_io)(lambda: _change_mode(change, path))  #525 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(chmod)  #523 (line in Coconut source)


@_coconut_tco  #528 (line in Coconut source)
def getmod(path: str) -> IO[Permissions]:  #528 (line in Coconut source)
    """getmod :: MonadIO io => FilePath -> io Permissions"""  #529 (line in Coconut source)
    return _coconut_tail_call_of(_any_monad)(_D.getPermissions(path).__fmap__(_from_system))  #530 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getmod)  #528 (line in Coconut source)


@_coconut_tco  #533 (line in Coconut source)
def setmod(permissions: Permissions, path: str) -> IO[Unit]:  #533 (line in Coconut source)
    """setmod :: MonadIO io => Permissions -> FilePath -> io ()"""  #534 (line in Coconut source)
    return _coconut_tail_call_of(_any_monad)(_D.setPermissions(path, _to_system(permissions)))  #535 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setmod)  #533 (line in Coconut source)


@_coconut_tco  #538 (line in Coconut source)
def copymod(source: str, target: str) -> IO[Unit]:  #538 (line in Coconut source)
    """copymod :: MonadIO io => FilePath -> FilePath -> io ()"""  #539 (line in Coconut source)
    return _coconut_tail_call_of(_any_monad)(_D.copyPermissions(source, target))  #540 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(copymod)  #538 (line in Coconut source)


@_coconut_tco  #543 (line in Coconut source)
def readable(p: Permissions) -> Permissions:  #543 (line in Coconut source)
    return _coconut_tail_call_of(p._replace)(can_read=True)  #543 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readable)  #543 (line in Coconut source)


@_coconut_tco  #546 (line in Coconut source)
def nonreadable(p: Permissions) -> Permissions:  #546 (line in Coconut source)
    return _coconut_tail_call_of(p._replace)(can_read=False)  #546 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nonreadable)  #546 (line in Coconut source)


@_coconut_tco  #549 (line in Coconut source)
def writable(p: Permissions) -> Permissions:  #549 (line in Coconut source)
    return _coconut_tail_call_of(p._replace)(can_write=True)  #549 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writable)  #549 (line in Coconut source)


@_coconut_tco  #552 (line in Coconut source)
def nonwritable(p: Permissions) -> Permissions:  #552 (line in Coconut source)
    return _coconut_tail_call_of(p._replace)(can_write=False)  #552 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nonwritable)  #552 (line in Coconut source)


@_coconut_tco  #555 (line in Coconut source)
def executable(p: Permissions) -> Permissions:  #555 (line in Coconut source)
    return _coconut_tail_call_of(p._replace)(can_execute=True)  #555 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(executable)  #555 (line in Coconut source)


@_coconut_tco  #558 (line in Coconut source)
def nonexecutable(p: Permissions) -> Permissions:  #558 (line in Coconut source)
    return _coconut_tail_call_of(p._replace)(can_execute=False)  #558 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nonexecutable)  #558 (line in Coconut source)


def _exactly(read: bool, write: bool, execute: bool) -> (_coconut.typing.Callable[[Permissions], Permissions]):  #561 (line in Coconut source)
    return const(Permissions(read, write, execute))  #562 (line in Coconut source)


#: ooo :: Permissions -> Permissions -- nothing's allowed
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_exactly)  #561 (line in Coconut source)


ooo = _exactly(False, False, False)  #566 (line in Coconut source)
#: roo :: Permissions -> Permissions
roo = _exactly(True, False, False)  #568 (line in Coconut source)
#: owo :: Permissions -> Permissions
owo = _exactly(False, True, False)  #570 (line in Coconut source)
#: oox :: Permissions -> Permissions
oox = _exactly(False, False, True)  #572 (line in Coconut source)
#: rwo :: Permissions -> Permissions
rwo = _exactly(True, True, False)  #574 (line in Coconut source)
#: rox :: Permissions -> Permissions
rox = _exactly(True, False, True)  #576 (line in Coconut source)
#: owx :: Permissions -> Permissions
owx = _exactly(False, True, True)  #578 (line in Coconut source)
#: rwx :: Permissions -> Permissions
rwx = _exactly(True, True, True)  #580 (line in Coconut source)


# Times and sizes:


@_coconut_tco  #586 (line in Coconut source)
def _utc_now() -> _datetime.datetime:  #586 (line in Coconut source)
    return _coconut_tail_call_of(_datetime.datetime.now)(_datetime.timezone.utc)  #586 (line in Coconut source)


#: date :: MonadIO io => io UTCTime
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_utc_now)  #586 (line in Coconut source)


date: IO[_datetime.datetime] = _io(_utc_now)  #590 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #590 (line in Coconut source)


@_coconut_tco  #593 (line in Coconut source)
def datefile(path: str) -> IO[_datetime.datetime]:  #593 (line in Coconut source)
    """datefile :: MonadIO io => FilePath -> io UTCTime -- when it was last changed"""  #594 (line in Coconut source)
    return _coconut_tail_call_of(_any_monad)(_D.getModificationTime(path))  #595 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(datefile)  #593 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #598 (line in Coconut source)

@_coconut_tco  #599 (line in Coconut source)
def time(action: IO[_coconut_typevar_A_3]) -> IO[(_coconut.typing.Tuple[_coconut_typevar_A_3, NominalDiffTime])]:  #598 (line in Coconut source)
    """time :: MonadIO io => io a -> io (a, NominalDiffTime) -- what it gives, and how long it took"""  #599 (line in Coconut source)

    def timed() -> (_coconut.typing.Tuple[_coconut_typevar_A_3, NominalDiffTime]):  #601 (line in Coconut source)
        start = _time.monotonic_ns()  #602 (line in Coconut source)
        result = unIO(action)  #603 (line in Coconut source)
        return (  #604 (line in Coconut source)
            result,  #605 (line in Coconut source)
            secondsToNominalDiffTime(_Fraction(_time.monotonic_ns() - start, 10**9)))  #606 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(timed, None, lambda: {"_coconut": lambda: _coconut, "_coconut_typevar_A_3": lambda: _coconut_typevar_A_3, "NominalDiffTime": lambda: NominalDiffTime})  #601 (line in Coconut source)


    return _coconut_tail_call_of(_io)(timed)  #609 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(time)  #598 (line in Coconut source)


if TYPE_CHECKING:  #612 (line in Coconut source)
    def _microseconds(length: _coconut.typing.Union[NominalDiffTime, float]) -> int:  #612 (line in Coconut source)

        _coconut_case_instance_0 = _coconut.instance_of(NominalDiffTime, _coconut.typing.cast(NominalDiffTime, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #614 (line in Coconut source)
        if _coconut.is_instance(length, _coconut_case_instance_0):  #614 (line in Coconut source)
            _coconut_case_length_0 = length  #614 (line in Coconut source)
            return int(_coconut_case_length_0.seconds() * 10**6)  #614 (line in Coconut source)
        return int(length * 10**6)  #615 (line in Coconut source)


else:  #612 (line in Coconut source)
    @_coconut_match_params('0 length', {"length": '_coconut.typing.Union[NominalDiffTime, float]', "return": 'int'})  #612 (line in Coconut source)
    def _microseconds(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #612 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #612 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #612 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #612 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #612 (line in Coconut source)
        if not _coconut_match_check_0:  #614 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #614 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("length" in _coconut_match_kwargs)):  #614 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("length")  #614 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_0, NominalDiffTime):  #614 (line in Coconut source)
                    _coconut_match_set_name_length = _coconut_match_temp_0  #614 (line in Coconut source)
                    if not _coconut_match_kwargs:  #614 (line in Coconut source)
                        _coconut_match_check_0 = True  #614 (line in Coconut source)
            if _coconut_match_check_0:  #614 (line in Coconut source)
                length = _coconut_match_set_name_length  #614 (line in Coconut source)

                return int(length.seconds() * 10**6)  #614 (line in Coconut source)

        if not _coconut_match_check_0:  #615 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #615 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("length" in _coconut_match_kwargs)):  #615 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("length")  #615 (line in Coconut source)
                _coconut_match_set_name_length = _coconut_match_temp_1  #615 (line in Coconut source)
                if not _coconut_match_kwargs:  #615 (line in Coconut source)
                    _coconut_match_check_0 = True  #615 (line in Coconut source)
            if _coconut_match_check_0:  #615 (line in Coconut source)
                length = _coconut_match_set_name_length  #615 (line in Coconut source)

                return int(length * 10**6)  #615 (line in Coconut source)



        if _coconut_match_check_0 is False:  #612 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _microseconds', _coconut_match_args, _coconut_match_kwargs)  #612 (line in Coconut source)




@_coconut_tco  #618 (line in Coconut source)
def sleep(length: _coconut.typing.Union[NominalDiffTime, float]) -> IO[Unit]:  #618 (line in Coconut source)
    """sleep :: MonadIO io => NominalDiffTime -> io () -- a number is of seconds"""  #619 (line in Coconut source)
    return _coconut_tail_call_of(_any_monad)(_threadDelay(_microseconds(length)))  #620 (line in Coconut source)


#: data FileStatus -- what stat gives, whose fields are Python's
if not TYPE_CHECKING: _coconut_lazy_annotate_def(sleep)  #618 (line in Coconut source)


if TYPE_CHECKING:  #624 (line in Coconut source)
    FileStatus = _coconut.TypeAliasType("FileStatus", '_os.stat_result')  # type: _coconut.typing.TypeAlias  #624 (line in Coconut source)
else:  #624 (line in Coconut source)
    FileStatus = _coconut_type_alias('FileStatus', '_os.stat_result', _coconut.globals())  #624 (line in Coconut source)



@_coconut_tco  #627 (line in Coconut source)
def stat(path: str) -> IO[FileStatus]:  #627 (line in Coconut source)
    """stat :: MonadIO io => FilePath -> io FileStatus"""  #628 (line in Coconut source)
    return _coconut_tail_call_of(_io)(lambda: _os.stat(path))  #629 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stat)  #627 (line in Coconut source)


@_coconut_tco  #632 (line in Coconut source)
def lstat(path: str) -> IO[FileStatus]:  #632 (line in Coconut source)
    """lstat :: MonadIO io => FilePath -> io FileStatus -- of a link itself"""  #633 (line in Coconut source)
    return _coconut_tail_call_of(_io)(lambda: _os.lstat(path))  #634 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lstat)  #632 (line in Coconut source)


@_coconut_tco  #637 (line in Coconut source)
def fileSize(status: FileStatus) -> Size:  #637 (line in Coconut source)
    """fileSize :: FileStatus -> Size"""  #638 (line in Coconut source)
    return _coconut_tail_call_of(Size)(status.st_size)  #639 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fileSize)  #637 (line in Coconut source)


@_coconut_tco  #642 (line in Coconut source)
def _posix_time(ns: int) -> NominalDiffTime:  #642 (line in Coconut source)
    return _coconut_tail_call_of(secondsToNominalDiffTime)(  #642 (line in Coconut source)
        _Fraction(ns, 10**9))  #643 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_posix_time)  #642 (line in Coconut source)


@_coconut_tco  #647 (line in Coconut source)
def accessTime(status: FileStatus) -> NominalDiffTime:  #647 (line in Coconut source)
    """accessTime :: FileStatus -> POSIXTime"""  #648 (line in Coconut source)
    return _coconut_tail_call_of(_posix_time)(status.st_atime_ns)  #649 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(accessTime)  #647 (line in Coconut source)


@_coconut_tco  #652 (line in Coconut source)
def modificationTime(status: FileStatus) -> NominalDiffTime:  #652 (line in Coconut source)
    """modificationTime :: FileStatus -> POSIXTime"""  #653 (line in Coconut source)
    return _coconut_tail_call_of(_posix_time)(status.st_mtime_ns)  #654 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modificationTime)  #652 (line in Coconut source)


@_coconut_tco  #657 (line in Coconut source)
def statusChangeTime(status: FileStatus) -> NominalDiffTime:  #657 (line in Coconut source)
    """statusChangeTime :: FileStatus -> POSIXTime"""  #658 (line in Coconut source)
    return _coconut_tail_call_of(_posix_time)(status.st_ctime_ns)  #659 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(statusChangeTime)  #657 (line in Coconut source)


def _is_kind(test: _coconut.typing.Callable[[int], bool]) -> (_coconut.typing.Callable[[FileStatus], bool]):  #662 (line in Coconut source)
    return lambda status: test(status.st_mode)  #662 (line in Coconut source)


#: isBlockDevice :: FileStatus -> Bool
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_kind)  #662 (line in Coconut source)


isBlockDevice = _is_kind(_stat.S_ISBLK)  #666 (line in Coconut source)
#: isCharacterDevice :: FileStatus -> Bool
isCharacterDevice = _is_kind(_stat.S_ISCHR)  #668 (line in Coconut source)
#: isNamedPipe :: FileStatus -> Bool
isNamedPipe = _is_kind(_stat.S_ISFIFO)  #670 (line in Coconut source)
#: isRegularFile :: FileStatus -> Bool
isRegularFile = _is_kind(_stat.S_ISREG)  #672 (line in Coconut source)
#: isDirectory :: FileStatus -> Bool
isDirectory = _is_kind(_stat.S_ISDIR)  #674 (line in Coconut source)
#: isSymbolicLink :: FileStatus -> Bool
isSymbolicLink = _is_kind(_stat.S_ISLNK)  #676 (line in Coconut source)
#: isSocket :: FileStatus -> Bool
isSocket = _is_kind(_stat.S_ISSOCK)  #678 (line in Coconut source)


@_coconut_tco  #681 (line in Coconut source)
def _changed_at(path: str) -> _datetime.datetime:  #681 (line in Coconut source)
    return _coconut_tail_call_of(_datetime.datetime.fromtimestamp)(_os.lstat(path).st_mtime, _datetime.timezone.utc)  #682 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_changed_at)  #681 (line in Coconut source)


@_coconut_tco  #685 (line in Coconut source)
def cmin(t: _datetime.datetime, path: str) -> IO[bool]:  #685 (line in Coconut source)
    """cmin :: MonadIO io => UTCTime -> FilePath -> io Bool -- whether it's changed after then"""  #686 (line in Coconut source)
    return _coconut_tail_call_of(_io)(lambda: _changed_at(path) > t)  #687 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cmin)  #685 (line in Coconut source)


@_coconut_tco  #690 (line in Coconut source)
def cmax(t: _datetime.datetime, path: str) -> IO[bool]:  #690 (line in Coconut source)
    """cmax :: MonadIO io => UTCTime -> FilePath -> io Bool -- whether it's changed before then"""  #691 (line in Coconut source)
    return _coconut_tail_call_of(_io)(lambda: _changed_at(path) < t)  #692 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cmax)  #690 (line in Coconut source)


if TYPE_CHECKING:  #696 (line in Coconut source)
    class _coconut_data_fields_Size(_coconut.data_ops, _coconut.NamedTuple("Size", [("count", 'int')])):  #696 (line in Coconut source)
        pass  #696 (line in Coconut source)
else:  #696 (line in Coconut source)
    _coconut_data_fields_Size = _coconut.NamedTuple("Size", [("count", 'int')])  #696 (line in Coconut source)
@deriving(Ord)  #695 (line in Coconut source)
class Size(_coconut_data_fields_Size):  #696 (line in Coconut source)
    """
    newtype Size = Size {_bytes :: Integer}
    -- of some data, made with B, KB, MiB, and so on, and shown by sz
    """  #700 (line in Coconut source)
    __slots__ = ()  #696 (line in Coconut source)
    _coconut_is_data = True  #696 (line in Coconut source)
    __match_args__ = ('count',)  #696 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #696 (line in Coconut source)
    def __eq__(self, other):  #696 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #696 (line in Coconut source)
    def __hash__(self):  #696 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #696 (line in Coconut source)
    if not TYPE_CHECKING:  #696 (line in Coconut source)
        count: int  #696 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #696 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #696 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #696 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #696 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #696 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (count,) = _coconut.data_field_getters(1)  #696 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #696 (line in Coconut source)

    def __show__(self) -> str:  #701 (line in Coconut source)
        return str(self.count)  #701 (line in Coconut source)


    @_coconut_tco  # type: ignore[override]  #703 (line in Coconut source)
    def __add__(self, other: Size) -> Size:  # type: ignore[override]  #703 (line in Coconut source)
        return _coconut_tail_call_of(Size)(self.count + other.count)  # type: ignore[override]  #703 (line in Coconut source)


    @_coconut_tco  #705 (line in Coconut source)
    def __sub__(self, other: Size) -> Size:  #705 (line in Coconut source)
        return _coconut_tail_call_of(Size)(self.count - other.count)  #705 (line in Coconut source)


    @_coconut_tco  # type: ignore[override]  #707 (line in Coconut source)
    def __mul__(self, n: int) -> Size:  # type: ignore[override]  #707 (line in Coconut source)
        return _coconut_tail_call_of(Size)(self.count * n)  # type: ignore[override]  #707 (line in Coconut source)


    __rmul__ = __mul__  # type: ignore  #709 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('count',))  # type: ignore  #709 (line in Coconut source)

@_coconut_tco  #712 (line in Coconut source)
def B(n: int) -> Size:  #712 (line in Coconut source)
    return _coconut_tail_call_of(Size)(n)  #712 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(B)  #712 (line in Coconut source)


@_coconut_tco  #715 (line in Coconut source)
def KB(n: int) -> Size:  #715 (line in Coconut source)
    return _coconut_tail_call_of(Size)(n * 1000)  #715 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(KB)  #715 (line in Coconut source)


@_coconut_tco  #718 (line in Coconut source)
def MB(n: int) -> Size:  #718 (line in Coconut source)
    return _coconut_tail_call_of(Size)(n * 1000**2)  #718 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(MB)  #718 (line in Coconut source)


@_coconut_tco  #721 (line in Coconut source)
def GB(n: int) -> Size:  #721 (line in Coconut source)
    return _coconut_tail_call_of(Size)(n * 1000**3)  #721 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(GB)  #721 (line in Coconut source)


@_coconut_tco  #724 (line in Coconut source)
def TB(n: int) -> Size:  #724 (line in Coconut source)
    return _coconut_tail_call_of(Size)(n * 1000**4)  #724 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(TB)  #724 (line in Coconut source)


@_coconut_tco  #727 (line in Coconut source)
def KiB(n: int) -> Size:  #727 (line in Coconut source)
    return _coconut_tail_call_of(Size)(n * 1024)  #727 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(KiB)  #727 (line in Coconut source)


@_coconut_tco  #730 (line in Coconut source)
def MiB(n: int) -> Size:  #730 (line in Coconut source)
    return _coconut_tail_call_of(Size)(n * 1024**2)  #730 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(MiB)  #730 (line in Coconut source)


@_coconut_tco  #733 (line in Coconut source)
def GiB(n: int) -> Size:  #733 (line in Coconut source)
    return _coconut_tail_call_of(Size)(n * 1024**3)  #733 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(GiB)  #733 (line in Coconut source)


@_coconut_tco  #736 (line in Coconut source)
def TiB(n: int) -> Size:  #736 (line in Coconut source)
    return _coconut_tail_call_of(Size)(n * 1024**4)  #736 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(TiB)  #736 (line in Coconut source)


def bytes(size: Size) -> int:  #739 (line in Coconut source)
    """bytes :: Integral n => Size -> n"""  #740 (line in Coconut source)
    return size.count  #741 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bytes)  #739 (line in Coconut source)


def kilobytes(size: Size) -> int:  #744 (line in Coconut source)
    """kilobytes :: Integral n => Size -> n -- rounded down, like the others"""  #745 (line in Coconut source)
    return size.count // 1000  #746 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(kilobytes)  #744 (line in Coconut source)


def megabytes(size: Size) -> int:  #749 (line in Coconut source)
    return size.count // 1000**2  #749 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(megabytes)  #749 (line in Coconut source)


def gigabytes(size: Size) -> int:  #752 (line in Coconut source)
    return size.count // 1000**3  #752 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gigabytes)  #752 (line in Coconut source)


def terabytes(size: Size) -> int:  #755 (line in Coconut source)
    return size.count // 1000**4  #755 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(terabytes)  #755 (line in Coconut source)


def kibibytes(size: Size) -> int:  #758 (line in Coconut source)
    return size.count // 1024  #758 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(kibibytes)  #758 (line in Coconut source)


def mebibytes(size: Size) -> int:  #761 (line in Coconut source)
    return size.count // 1024**2  #761 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mebibytes)  #761 (line in Coconut source)


def gibibytes(size: Size) -> int:  #764 (line in Coconut source)
    return size.count // 1024**3  #764 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gibibytes)  #764 (line in Coconut source)


def tebibytes(size: Size) -> int:  #767 (line in Coconut source)
    return size.count // 1024**4  #767 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tebibytes)  #767 (line in Coconut source)


def _show_size(size: Size) -> str:  #770 (line in Coconut source)
    # (turtle doesn't pad what's after the dot, so 1030 bytes are 1.30 KB there)
    power = next((k for k in (4, 3, 2, 1) if size.count >= 1000**k), 0)  #772 (line in Coconut source)
    whole, rest = divmod(size.count // 1000**max(power - 1, 0), 1000)  #773 (line in Coconut source)
    return f"{whole}.{rest:03} {'BKMGT'[power]}B" if power else f"{size.count} B"  #774 (line in Coconut source)


#: sz :: Format r (Size -> r) -- like 2.387 MB
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_show_size)  #770 (line in Coconut source)


sz: Format = makeFormat(_show_size)  #778 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #778 (line in Coconut source)


@_coconut_tco  #781 (line in Coconut source)
def _disk_usage(path: str) -> int:  #781 (line in Coconut source)
    if _os.path.isdir(path):  #786 (line in Coconut source)
        return sum(  #782 (line in Coconut source)
            (_os.path.getsize(child)  #783 (line in Coconut source)
            for _, child in _descending(path, lambda _, _dir: True)  #784 (line in Coconut source)
            if _os.path.isfile(child)))  #785 (line in Coconut source)
    return _coconut_tail_call_of(_os.path.getsize)(path)  #786 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_disk_usage)  #781 (line in Coconut source)


@_coconut_tco  #789 (line in Coconut source)
def du(path: str) -> IO[Size]:  #789 (line in Coconut source)
    """du :: MonadIO io => FilePath -> io Size -- of a file, or of all of the files under a directory"""  #790 (line in Coconut source)
    return _coconut_tail_call_of(_io)(lambda: Size(_disk_usage(path)))  #791 (line in Coconut source)


# Programs:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(du)  #789 (line in Coconut source)


def _is_executable(path: str) -> bool:  #797 (line in Coconut source)
    return (_os.path.isfile(path) and _D._get_permissions(path).executable)  #798 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_executable)  #797 (line in Coconut source)


@_coconut_tco  #802 (line in Coconut source)
def whichAll(command: str) -> Shell[str]:  #802 (line in Coconut source)
    """whichAll :: FilePath -> Shell FilePath -- every program with this name that's on the PATH"""  #803 (line in Coconut source)
    return _coconut_tail_call_of(Shell)(lambda step: all(map(step, (  #804 (line in Coconut source)
        path for directory in _os.environ.get("PATH", "").split(_os.pathsep)  #805 (line in Coconut source)
        for path in [combine(directory, command),] if _is_executable(path)))))  #806 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(whichAll)  #802 (line in Coconut source)


@_coconut_tco  #810 (line in Coconut source)
def which(command: str) -> IO[Maybe[str]]:  #810 (line in Coconut source)
    """which :: MonadIO io => FilePath -> io (Maybe FilePath)"""  #811 (line in Coconut source)
    return _coconut_tail_call_of(fold)(limit(1, whichAll(command)), _F.head)  #812 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(which)  #810 (line in Coconut source)


@_coconut_tco  #815 (line in Coconut source)
def exit(code: ExitCode) -> IO[T.Any]:  #815 (line in Coconut source)
    """exit :: MonadIO io => ExitCode -> io a"""  #816 (line in Coconut source)
    return _coconut_tail_call_of(_any_monad)(exitWith(code))  #817 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(exit)  #815 (line in Coconut source)


def _raise(exc: BaseException) -> T.Any:  #820 (line in Coconut source)
    raise exc  #821 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_raise)  #820 (line in Coconut source)


@_coconut_tco  #824 (line in Coconut source)
def die(message: str) -> IO[T.Any]:  #824 (line in Coconut source)
    """die :: MonadIO io => Text -> io a -- raises an IOError"""  #825 (line in Coconut source)
    return _coconut_tail_call_of(_io)(lambda: _raise(OSError(message)))  #826 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(die)  #824 (line in Coconut source)


_coconut_typevar_M_0 = _coconut.typing.TypeVar("_coconut_typevar_M_0", infer_variance=True)  #829 (line in Coconut source)

@_coconut_tco  #833 (line in Coconut source)
def _coconut_op_U2e_U26_U26_U2e(first: _coconut_typevar_M_0, second: _coconut_typevar_M_0) -> _coconut_typevar_M_0:  #829 (line in Coconut source)
    """
    (.&&.) :: Monad m => m ExitCode -> m ExitCode -> m ExitCode
    -- the second command only if the first succeeds
    """  #833 (line in Coconut source)
    return _coconut_tail_call_of(first.__bind__)(lambda code: second if code == ExitSuccess() else pure(code))  # type: ignore  #834 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2e_U26_U26_U2e)  #829 (line in Coconut source)


_coconut_typevar_M_1 = _coconut.typing.TypeVar("_coconut_typevar_M_1", infer_variance=True)  #837 (line in Coconut source)

@_coconut_tco  #841 (line in Coconut source)
def _coconut_op_U2e_U7c_U7c_U2e(first: _coconut_typevar_M_1, second: _coconut_typevar_M_1) -> _coconut_typevar_M_1:  #837 (line in Coconut source)
    """
    (.||.) :: Monad m => m ExitCode -> m ExitCode -> m ExitCode
    -- the second command only if the first fails
    """  #841 (line in Coconut source)
    return _coconut_tail_call_of(first.__bind__)(lambda code: second if code != ExitSuccess() else pure(code))  # type: ignore  #842 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2e_U7c_U7c_U2e)  #837 (line in Coconut source)


class ProcFailed(Exception):  #845 (line in Coconut source)
    """data ProcFailed = ProcFailed {procCommand :: Text, procArguments :: [Text], procExitCode :: ExitCode}"""  #846 (line in Coconut source)

    def __init__(  #848 (line in Coconut source)
        self,  #849 (line in Coconut source)
        procCommand: str,  #850 (line in Coconut source)
        procArguments: T.List[str],  #851 (line in Coconut source)
        procExitCode: ExitCode  #852 (line in Coconut source)
        ) -> None:  #853 (line in Coconut source)
        super().__init__(procCommand, procArguments, procExitCode)  #854 (line in Coconut source)
        self.procCommand = procCommand  #855 (line in Coconut source)
        self.procArguments = procArguments  #856 (line in Coconut source)
        self.procExitCode = procExitCode  #857 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #857 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #857 (line in Coconut source)

class ShellFailed(Exception):  #860 (line in Coconut source)
    """data ShellFailed = ShellFailed {shellCommandLine :: Text, shellExitCode :: ExitCode}"""  #861 (line in Coconut source)

    def __init__(self, shellCommandLine: str, shellExitCode: ExitCode) -> None:  #863 (line in Coconut source)
        super().__init__(shellCommandLine, shellExitCode)  #864 (line in Coconut source)
        self.shellCommandLine = shellCommandLine  #865 (line in Coconut source)
        self.shellExitCode = shellExitCode  #866 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #866 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #866 (line in Coconut source)

def _gives(handle: T.Any, line: Line) -> bool:  #869 (line in Coconut source)
    """Writes a line, and whether whatever reads them is still there."""  #870 (line in Coconut source)
    try:  #871 (line in Coconut source)
        handle.write(line + "\n")  #872 (line in Coconut source)
        handle.flush()  #873 (line in Coconut source)
    except ValueError:  #874 (line in Coconut source)
        return False  #875 (line in Coconut source)
    except OSError as err:  #876 (line in Coconut source)
        if not is_closed(err):  #877 (line in Coconut source)
            raise  #878 (line in Coconut source)
        return False  #879 (line in Coconut source)
    return True  #880 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_gives)  #869 (line in Coconut source)


def _closed(handle: T.Any) -> (_coconut.typing.Tuple[()]):  #883 (line in Coconut source)
    try:  #884 (line in Coconut source)
        handle.close()  #885 (line in Coconut source)
    except ValueError:  #886 (line in Coconut source)
        return ()  #887 (line in Coconut source)
    except OSError as err:  #888 (line in Coconut source)
        if not is_closed(err):  #889 (line in Coconut source)
            raise  #890 (line in Coconut source)
    return ()  #891 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_closed)  #883 (line in Coconut source)


@_coconut_tco  #894 (line in Coconut source)
def _feeding(handle: T.Any, s: Shell[Line]) -> IO[Unit]:  #894 (line in Coconut source)
    """Gives the lines of a Shell to a command, as long as it wants them."""  #895 (line in Coconut source)
    return _coconut_tail_call_of((finally_))(IO(lambda: (asShell(s).feed(_coconut_partial(_gives, handle)), ())[1]), IO(  #896 (line in Coconut source)
        lambda: _closed(handle)))  #897 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_feeding)  #894 (line in Coconut source)


_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #901 (line in Coconut source)

@_coconut_tco  #910 (line in Coconut source)
def _with_command(  #901 (line in Coconut source)
    cp: _P.CreateProcess,  #902 (line in Coconut source)
    s: Shell[Line],  #903 (line in Coconut source)
    use: _coconut.typing.Callable[[T.Any, T.Any, Async[Unit], _P.ProcessHandle], _coconut_typevar_R_0]) -> _coconut_typevar_R_0:  #904 (line in Coconut source)
    """
    Runs a command whose input is the lines of a Shell, and gives what it
    writes to, what gives it its input, and the command itself to a function,
    after which it's stopped, if it's still running.
    """  #910 (line in Coconut source)

    @_coconut_tco  #912 (line in Coconut source)
    def running(  #912 (line in Coconut source)
        stdin_: Maybe[T.Any],  #913 (line in Coconut source)
        out: Maybe[T.Any],  #914 (line in Coconut source)
        errors: Maybe[T.Any],  #915 (line in Coconut source)
        ph: _P.ProcessHandle  #916 (line in Coconut source)
        ) -> IO[_coconut_typevar_R_0]:  #917 (line in Coconut source)
        return _coconut_tail_call_of(withAsync)(_feeding(stdin_.x, s) if (isinstance)(stdin_, Just) else IO.__pure__(()), lambda feeder:  #918 (line in Coconut source)
            # (it's terminated before the feeder is, which could be waiting for it to read something)
            ((finally_)(IO(lambda: use(out, errors, feeder, ph)), _P.terminateProcess(ph))))  #920 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(running, None, lambda: {"Maybe": lambda: Maybe, "T": lambda: T,  #912 (line in Coconut source)
        "_P": lambda: _P,  #916 (line in Coconut source)
        "IO": lambda: IO, "_coconut_typevar_R_0": lambda: _coconut_typevar_R_0})  #917 (line in Coconut source)


    return _coconut_tail_call_of(unIO)(_P.withCreateProcess(cp, running))  #923 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_command)  #901 (line in Coconut source)


def _finished(feeder: Async[Unit], ph: _P.ProcessHandle) -> ExitCode:  #926 (line in Coconut source)
    """Waits for a command, whose exit code this is, unless there was an exception in making its input."""  #927 (line in Coconut source)
    code = unIO(_P.waitForProcess(ph))  #928 (line in Coconut source)
    _coconut_case_match_to_0 = unIO(poll(feeder))  #929 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #930 (line in Coconut source)
    if TYPE_CHECKING:  #930 (line in Coconut source)
        _coconut_match_set_name_exc = _coconut_sentinel  #930 (line in Coconut source)
        exc = _coconut_sentinel  #930 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just):  #930 (line in Coconut source)
        _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #930 (line in Coconut source)
        if _coconut_match_temp_2 is not None:  #930 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_temp_2[0]  #930 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_temp_3, Left):  #930 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_3, Left, 'Left', 1)  # type: _coconut_matched_fields  #930 (line in Coconut source)
                if _coconut_match_temp_4 is not None:  #930 (line in Coconut source)
                    _coconut_match_set_name_exc = _coconut_match_temp_4[0]  #930 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #930 (line in Coconut source)
    if _coconut_case_match_check_0:  #930 (line in Coconut source)
        exc = _coconut_match_set_name_exc  #930 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #930 (line in Coconut source)
        raise exc  #931 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #932 (line in Coconut source)
        return code  #933 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_finished)  #926 (line in Coconut source)


@_coconut_tco  #936 (line in Coconut source)
def _piped(cp: _P.CreateProcess, errors: bool=False) -> _P.CreateProcess:  #936 (line in Coconut source)
    return _coconut_tail_call_of(cp._replace)(  #936 (line in Coconut source)
        std_in=_P.CreatePipe(),  #937 (line in Coconut source)
        std_out=_P.CreatePipe(),  #938 (line in Coconut source)
        std_err=_P.CreatePipe() if errors else _P.Inherit())  #939 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_piped)  #936 (line in Coconut source)


@_coconut_tco  #943 (line in Coconut source)
def system(cp: _P.CreateProcess, s: Shell[Line]) -> IO[ExitCode]:  #943 (line in Coconut source)
    """
    system :: MonadIO io => CreateProcess -> Shell Line -> io ExitCode
    -- the most general way to run a command, whose std_in should be CreatePipe()
    """  #947 (line in Coconut source)
    return _coconut_tail_call_of(_io)(lambda: _with_command(cp, s, lambda _, _errors, feeder, ph: _finished(feeder, ph)))  #948 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(system)  #943 (line in Coconut source)


@_coconut_tco  #951 (line in Coconut source)
def systemStrict(cp: _P.CreateProcess, s: Shell[Line]) -> IO[(_coconut.typing.Tuple[ExitCode, str])]:  #951 (line in Coconut source)
    """systemStrict :: MonadIO io => CreateProcess -> Shell Line -> io (ExitCode, Text)"""  #952 (line in Coconut source)
    return _coconut_tail_call_of(_io)(lambda: _with_command(_piped(cp), s, _read_all))  #953 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(systemStrict)  #951 (line in Coconut source)


def _read_all(  #956 (line in Coconut source)
    out: T.Any,  #957 (line in Coconut source)
    _: T.Any,  #958 (line in Coconut source)
    feeder: Async[Unit],  #959 (line in Coconut source)
    ph: _P.ProcessHandle) -> (  #960 (line in Coconut source)
    _coconut.typing.Tuple[ExitCode, str]):  #961 (line in Coconut source)
    text = out.x.read()  #962 (line in Coconut source)
    return (_finished(feeder, ph), text)  #963 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_all)  #956 (line in Coconut source)


@_coconut_tco  #966 (line in Coconut source)
def systemStrictWithErr(  #966 (line in Coconut source)
    cp: _P.CreateProcess,  #967 (line in Coconut source)
    s: Shell[Line]  #968 (line in Coconut source)
    ) -> IO[(_coconut.typing.Tuple[ExitCode, str, str])]:  #969 (line in Coconut source)
    """systemStrictWithErr :: MonadIO io => CreateProcess -> Shell Line -> io (ExitCode, Text, Text)"""  #970 (line in Coconut source)
    return _coconut_tail_call_of(_io)(lambda: _with_command(_piped(cp, errors=True), s, _read_both))  #971 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(systemStrictWithErr)  #966 (line in Coconut source)


def _read_both(  #974 (line in Coconut source)
    out: T.Any,  #975 (line in Coconut source)
    errors: T.Any,  #976 (line in Coconut source)
    feeder: Async[Unit],  #977 (line in Coconut source)
    ph: _P.ProcessHandle) -> (  #978 (line in Coconut source)
    _coconut.typing.Tuple[ExitCode, str, str]):  #979 (line in Coconut source)
    reader = unIO(async_(IO(errors.x.read)))  #980 (line in Coconut source)
    code, text = _read_all(out, errors, feeder, ph)  #981 (line in Coconut source)
    return (code, text, unIO(_wait(reader)))  #982 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_both)  #974 (line in Coconut source)


def _succeeded(feeder: Async[Unit], ph: _P.ProcessHandle) -> bool:  #985 (line in Coconut source)
    """True, or it raises a command's exit code if it failed."""  #986 (line in Coconut source)
    code = _finished(feeder, ph)  #987 (line in Coconut source)
    if (isinstance)(code, ExitFailure):  #988 (line in Coconut source)
        unIO(exitWith(code))  #989 (line in Coconut source)
    return True  #990 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_succeeded)  #985 (line in Coconut source)


@_coconut_tco  #993 (line in Coconut source)
def stream(cp: _P.CreateProcess, s: Shell[Line]) -> Shell[Line]:  #993 (line in Coconut source)
    """
    stream :: CreateProcess -> Shell Line -> Shell Line
    -- the lines that a command writes, as it writes them; if it fails, then
    --  its exit code is raised after them
    """  #998 (line in Coconut source)
    return _coconut_tail_call_of(Shell)(lambda step: _with_command(_piped(cp), s, lambda out, _, feeder, ph: (  #999 (line in Coconut source)
        inhandle(out.x).feed(step) and _succeeded(feeder, ph))))  #1000 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stream)  #993 (line in Coconut source)


@_coconut_tco  #1004 (line in Coconut source)
def streamWithErr(cp: _P.CreateProcess, s: Shell[Line]) -> Shell[Either[Line, Line]]:  #1004 (line in Coconut source)
    """
    streamWithErr :: CreateProcess -> Shell Line -> Shell (Either Line Line)
    -- with what it writes to stderr, as Lefts
    """  #1008 (line in Coconut source)
    return _coconut_tail_call_of(Shell)(lambda step: _with_command(_piped(cp, errors=True), s, lambda out, errors, feeder, ph: (  #1009 (line in Coconut source)
        _merged(  #1010 (line in Coconut source)
            inhandle(out.x).__fmap__(Right),  #1011 (line in Coconut source)
            inhandle(errors.x).__fmap__(Left),  #1012 (line in Coconut source)
            _P.terminateProcess(ph)  #1013 (line in Coconut source)
        ).feed(step)  #1014 (line in Coconut source)
        and _succeeded(feeder, ph))))  #1015 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(streamWithErr)  #1004 (line in Coconut source)


@_coconut_tco  #1019 (line in Coconut source)
def _procs(command: str, args: _coconut.typing.Iterable[str]) -> _P.CreateProcess:  #1019 (line in Coconut source)
    return _coconut_tail_call_of(_P.proc(  #1019 (line in Coconut source)
        command, args  #1020 (line in Coconut source)
        )._replace)(std_in=_P.CreatePipe())  #1021 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_procs)  #1019 (line in Coconut source)


@_coconut_tco  #1024 (line in Coconut source)
def _shells(line: str) -> _P.CreateProcess:  #1024 (line in Coconut source)
    return _coconut_tail_call_of(_P.shell(line)._replace)(  #1024 (line in Coconut source)
        std_in=_P.CreatePipe())  #1025 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shells)  #1024 (line in Coconut source)


@_coconut_tco  #1029 (line in Coconut source)
def proc(command: str, args: _coconut.typing.Iterable[str], s: Shell[Line]) -> IO[ExitCode]:  #1029 (line in Coconut source)
    """
    proc :: MonadIO io => Text -> [Text] -> Shell Line -> io ExitCode
    -- runs a program with some arguments and its input (empty for none)
    """  #1033 (line in Coconut source)
    return _coconut_tail_call_of(system)(_procs(command, args), s)  #1034 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(proc)  #1029 (line in Coconut source)


@_coconut_tco  #1037 (line in Coconut source)
def shell(line: str, s: Shell[Line]) -> IO[ExitCode]:  #1037 (line in Coconut source)
    """
    shell :: MonadIO io => Text -> Shell Line -> io ExitCode
    -- runs a command line of the system's shell; proc is safer, as nothing in its arguments is special
    """  #1041 (line in Coconut source)
    return _coconut_tail_call_of(system)(_shells(line), s)  #1042 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shell)  #1037 (line in Coconut source)


@_coconut_tco  #1045 (line in Coconut source)
def procs(command: str, args: _coconut.typing.Iterable[str], s: Shell[Line]) -> IO[Unit]:  #1045 (line in Coconut source)
    """procs :: MonadIO io => Text -> [Text] -> Shell Line -> io () -- raises ProcFailed if it fails"""  #1046 (line in Coconut source)
    arguments_ = list(args)  #1047 (line in Coconut source)
    return _coconut_tail_call_of(_any_monad)(asIO(proc(command, arguments_, s)).__fmap__(  #1048 (line in Coconut source)
        lambda code: () if code == ExitSuccess() else _raise(  #1049 (line in Coconut source)
            ProcFailed(command, arguments_, code))))  #1050 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(procs)  #1045 (line in Coconut source)


@_coconut_tco  #1055 (line in Coconut source)
def shells(line: str, s: Shell[Line]) -> IO[Unit]:  #1055 (line in Coconut source)
    """shells :: MonadIO io => Text -> Shell Line -> io () -- raises ShellFailed if it fails"""  #1056 (line in Coconut source)
    return _coconut_tail_call_of(_any_monad)(asIO(shell(line, s)).__fmap__(  #1057 (line in Coconut source)
        lambda code: () if code == ExitSuccess() else _raise(ShellFailed(line, code))))  #1058 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shells)  #1055 (line in Coconut source)


@_coconut_tco  #1062 (line in Coconut source)
def inproc(command: str, args: _coconut.typing.Iterable[str], s: Shell[Line]) -> Shell[Line]:  #1062 (line in Coconut source)
    """inproc :: Text -> [Text] -> Shell Line -> Shell Line -- the lines that a program writes"""  #1063 (line in Coconut source)
    return _coconut_tail_call_of(stream)(_procs(command, args), s)  #1064 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inproc)  #1062 (line in Coconut source)


@_coconut_tco  #1067 (line in Coconut source)
def inshell(line: str, s: Shell[Line]) -> Shell[Line]:  #1067 (line in Coconut source)
    """inshell :: Text -> Shell Line -> Shell Line"""  #1068 (line in Coconut source)
    return _coconut_tail_call_of(stream)(_shells(line), s)  #1069 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inshell)  #1067 (line in Coconut source)


@_coconut_tco  #1072 (line in Coconut source)
def inprocWithErr(  #1072 (line in Coconut source)
    command: str,  #1073 (line in Coconut source)
    args: _coconut.typing.Iterable[str],  #1074 (line in Coconut source)
    s: Shell[Line]  #1075 (line in Coconut source)
    ) -> Shell[Either[Line, Line]]:  #1076 (line in Coconut source)
    """inprocWithErr :: Text -> [Text] -> Shell Line -> Shell (Either Line Line)"""  #1077 (line in Coconut source)
    return _coconut_tail_call_of(streamWithErr)(_procs(command, args), s)  #1078 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inprocWithErr)  #1072 (line in Coconut source)


@_coconut_tco  #1081 (line in Coconut source)
def inshellWithErr(line: str, s: Shell[Line]) -> Shell[Either[Line, Line]]:  #1081 (line in Coconut source)
    """inshellWithErr :: Text -> Shell Line -> Shell (Either Line Line)"""  #1082 (line in Coconut source)
    return _coconut_tail_call_of(streamWithErr)(_shells(line), s)  #1083 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inshellWithErr)  #1081 (line in Coconut source)


@_coconut_tco  #1086 (line in Coconut source)
def procStrict(command: str, args: _coconut.typing.Iterable[str], s: Shell[Line]) -> IO[(_coconut.typing.Tuple[ExitCode, str])]:  #1086 (line in Coconut source)
    """procStrict :: MonadIO io => Text -> [Text] -> Shell Line -> io (ExitCode, Text)"""  #1087 (line in Coconut source)
    return _coconut_tail_call_of(systemStrict)(_procs(command, args), s)  #1088 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(procStrict)  #1086 (line in Coconut source)


@_coconut_tco  #1091 (line in Coconut source)
def shellStrict(line: str, s: Shell[Line]) -> IO[(_coconut.typing.Tuple[ExitCode, str])]:  #1091 (line in Coconut source)
    """shellStrict :: MonadIO io => Text -> Shell Line -> io (ExitCode, Text)"""  #1092 (line in Coconut source)
    return _coconut_tail_call_of(systemStrict)(_shells(line), s)  #1093 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shellStrict)  #1091 (line in Coconut source)


@_coconut_tco  #1096 (line in Coconut source)
def procStrictWithErr(  #1096 (line in Coconut source)
    command: str,  #1097 (line in Coconut source)
    args: _coconut.typing.Iterable[str],  #1098 (line in Coconut source)
    s: Shell[Line]  #1099 (line in Coconut source)
    ) -> IO[(_coconut.typing.Tuple[ExitCode, str, str])]:  #1100 (line in Coconut source)
    """procStrictWithErr :: MonadIO io => Text -> [Text] -> Shell Line -> io (ExitCode, Text, Text)"""  #1101 (line in Coconut source)
    return _coconut_tail_call_of(systemStrictWithErr)(_procs(command, args), s)  #1102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(procStrictWithErr)  #1096 (line in Coconut source)


@_coconut_tco  #1105 (line in Coconut source)
def shellStrictWithErr(line: str, s: Shell[Line]) -> IO[(_coconut.typing.Tuple[ExitCode, str, str])]:  #1105 (line in Coconut source)
    """shellStrictWithErr :: MonadIO io => Text -> Shell Line -> io (ExitCode, Text, Text)"""  #1106 (line in Coconut source)
    return _coconut_tail_call_of(systemStrictWithErr)(_shells(line), s)  #1107 (line in Coconut source)


# Concurrency:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shellStrictWithErr)  #1105 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #1113 (line in Coconut source)

@_coconut_tco  #1114 (line in Coconut source)
def fork(action: IO[_coconut_typevar_A_4]) -> Managed[Async[_coconut_typevar_A_4]]:  #1113 (line in Coconut source)
    """fork :: MonadManaged managed => IO a -> managed (Async a) -- cancelled after the block, if it's not done"""  #1114 (line in Coconut source)
    return _coconut_tail_call_of(using)(managed(lambda use: withAsync(asIO(action), use)))  #1115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fork)  #1113 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #1118 (line in Coconut source)

@_coconut_tco  #1119 (line in Coconut source)
def wait(a: Async[_coconut_typevar_A_5]) -> IO[_coconut_typevar_A_5]:  #1118 (line in Coconut source)
    """wait :: MonadIO io => Async a -> io a"""  #1119 (line in Coconut source)
    return _coconut_tail_call_of(_any_monad)(_wait(a))  #1120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(wait)  #1118 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #1123 (line in Coconut source)

@_coconut_tco  #1124 (line in Coconut source)
def parallel(actions: _coconut.typing.Iterable[IO[_coconut_typevar_A_6]]) -> Shell[_coconut_typevar_A_6]:  #1123 (line in Coconut source)
    """parallel :: [IO a] -> Shell a -- does them all at once, and gives their results in order"""  #1124 (line in Coconut source)
    return _coconut_tail_call_of(Shell)(lambda step: unIO(bracket(  #1125 (line in Coconut source)
        IO(lambda: [unIO(async_(asIO(action))) for action in actions]),  #1126 (line in Coconut source)
        cancelMany,  #1127 (line in Coconut source)
        lambda running: IO(lambda: all((step(unIO(_wait(a))) for a in running))))))  #1128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parallel)  #1123 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #1132 (line in Coconut source)

@_coconut_tco  #1133 (line in Coconut source)
def _handing(slot: TMVar[Maybe[_coconut_typevar_A_7]], done: TVar[bool], x: Maybe[_coconut_typevar_A_7]) -> bool:  #1132 (line in Coconut source)
    """Waits until x is taken, or until nothing more is, and gives which of them it was."""  #1133 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(atomically(orElse(  #1134 (line in Coconut source)
        putTMVar(slot, x).__fmap__(const(True)),  #1135 (line in Coconut source)
        readTVar(done).__bind__(lambda stopped: pure(False) if stopped else _retry))))  #1136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_handing)  #1132 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #1140 (line in Coconut source)
_coconut_typevar_R_1 = _coconut.typing.TypeVar("_coconut_typevar_R_1", infer_variance=True)  #1140 (line in Coconut source)

@_coconut_tco  #1141 (line in Coconut source)
def _alongside(s: Shell[_coconut_typevar_A_8], use: _coconut.typing.Callable[[_coconut.typing.Callable[[], Maybe[_coconut_typevar_A_8]]], _coconut_typevar_R_1]) -> _coconut_typevar_R_1:  #1140 (line in Coconut source)
    """Runs a Shell in another thread, for a function that asks for its values one by one."""  #1141 (line in Coconut source)
    slot: TMVar[Maybe[_coconut_typevar_A_8]] = unIO(newEmptyTMVarIO)  #1142 (line in Coconut source)
    done: TVar[bool] = unIO(newTVarIO(False))  #1143 (line in Coconut source)
    giving = IO(  #1144 (line in Coconut source)
        lambda: (  #1145 (line in Coconut source)
            asShell(s).feed(lambda x: _handing(slot, done, Just(x))),  #1146 (line in Coconut source)
            _handing(slot, done, nothing)  #1147 (line in Coconut source)
        )[0])  #1148 (line in Coconut source)
    ask = lambda running: lambda: unIO(atomically(orElse(  #1150 (line in Coconut source)
        takeTMVar(slot), waitSTM(running).__fmap__(const(nothing)))))  #1151 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(withAsync(giving, lambda running:  #1153 (line in Coconut source)
        ((finally_)(IO(lambda: use(ask(running))), atomically(writeTVar(done, True))))))  #1154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_alongside)  #1140 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #1158 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #1158 (line in Coconut source)

@_coconut_tco  #1159 (line in Coconut source)
def paste(first: Shell[_coconut_typevar_A_9], second: Shell[_coconut_typevar_B_0]) -> Shell[(_coconut.typing.Tuple[_coconut_typevar_A_9, _coconut_typevar_B_0])]:  #1158 (line in Coconut source)
    """paste :: Shell a -> Shell b -> Shell (a, b) -- as zip does, running both at once"""  #1159 (line in Coconut source)
    return _coconut_tail_call_of(Shell)(lambda step: _alongside(second, _pasted(first, step)))  #1160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(paste)  #1158 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #1163 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #1163 (line in Coconut source)

def _pasted(first: Shell[_coconut_typevar_A_10], step: _coconut.typing.Callable[[(_coconut.typing.Tuple[_coconut_typevar_A_10, _coconut_typevar_B_1])], bool]) -> (_coconut.typing.Callable[[_coconut.typing.Callable[[], Maybe[_coconut_typevar_B_1]]], bool]):  #1163 (line in Coconut source)
    def use(ask: _coconut.typing.Callable[[], Maybe[_coconut_typevar_B_1]]) -> bool:  #1164 (line in Coconut source)
        # (whether step wants more is the only thing that matters in the end)
        answers = _deque([True,], maxlen=1)  #1166 (line in Coconut source)

        def each(x: _coconut_typevar_A_10) -> bool:  #1168 (line in Coconut source)
            y = ask()  #1169 (line in Coconut source)
            if (isinstance)(y, Just):  #1170 (line in Coconut source)
                answers.append(step((x, y.x)))  #1171 (line in Coconut source)
                return answers[0]  #1172 (line in Coconut source)
            return False  #1173 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(each, None, lambda: {"_coconut_typevar_A_10": lambda: _coconut_typevar_A_10, "bool": lambda: bool})  #1168 (line in Coconut source)


        asShell(first).feed(each)  #1175 (line in Coconut source)
        return answers[0]  #1176 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(use, None, lambda: {"_coconut": lambda: _coconut, "Maybe": lambda: Maybe, "_coconut_typevar_B_1": lambda: _coconut_typevar_B_1, "bool": lambda: bool})  #1164 (line in Coconut source)


    return use  #1178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pasted)  #1163 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #1181 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #1181 (line in Coconut source)

@_coconut_tco  #1182 (line in Coconut source)
def _merged(first: Shell[_coconut_typevar_A_11], second: Shell[_coconut_typevar_B_2], stop: IO[Unit]) -> Shell[_coconut.typing.Union[_coconut_typevar_A_11, _coconut_typevar_B_2]]:  #1181 (line in Coconut source)
    """The values of both, as they're made, and stop, which ends them, for when no more are wanted."""  #1182 (line in Coconut source)

    @_coconut_tco  #1184 (line in Coconut source)
    def feed(step: _coconut.typing.Callable[[_coconut.typing.Union[_coconut_typevar_A_11, _coconut_typevar_B_2]], bool]) -> bool:  #1184 (line in Coconut source)
        slot: TMVar[Maybe[_coconut.typing.Union[_coconut_typevar_A_11, _coconut_typevar_B_2]]] = unIO(newEmptyTMVarIO)  #1185 (line in Coconut source)
        done: TVar[bool] = unIO(newTVarIO(False))  #1186 (line in Coconut source)

        @_coconut_tco  #1188 (line in Coconut source)
        def giving(s: Shell[_coconut.typing.Union[_coconut_typevar_A_11, _coconut_typevar_B_2]]) -> IO[object]:  #1188 (line in Coconut source)
            return _coconut_tail_call_of((finally_))(IO(lambda: s.feed(lambda x: _handing(slot, done, Just(x)))), IO(  #1189 (line in Coconut source)
                lambda: _handing(slot, done, nothing)))  #1190 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(giving, None, lambda: {"Shell": lambda: Shell, "_coconut": lambda: _coconut, "_coconut_typevar_A_11": lambda: _coconut_typevar_A_11, "_coconut_typevar_B_2": lambda: _coconut_typevar_B_2, "IO": lambda: IO, "object": lambda: object})  #1188 (line in Coconut source)


        @_coconut_tco  #1193 (line in Coconut source)
        def taking(ended: int) -> bool:  #1193 (line in Coconut source)
            while True:  #1193 (line in Coconut source)
                if ended == 2:  #1194 (line in Coconut source)
                    return True  #1195 (line in Coconut source)
                x = unIO(atomically(takeTMVar(slot)))  #1196 (line in Coconut source)
                if (isinstance)(x, Just):  #1197 (line in Coconut source)
                    if step(x.x):  #1198 (line in Coconut source)
                        try:  #1198 (line in Coconut source)
                            _coconut_tre_check_0 = taking is _coconut_recursive_func_0  #1198 (line in Coconut source)
                        except _coconut.NameError:  #1198 (line in Coconut source)
                            _coconut_tre_check_0 = False  #1198 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #1198 (line in Coconut source)
                            continue  #1198 (line in Coconut source)
                        else:  #1198 (line in Coconut source)
                            return _coconut_tail_call_of(taking)(ended)  #1198 (line in Coconut source)
                    return False  #1198 (line in Coconut source)
                try:  #1199 (line in Coconut source)
                    _coconut_tre_check_0 = taking is _coconut_recursive_func_0  #1199 (line in Coconut source)
                except _coconut.NameError:  #1199 (line in Coconut source)
                    _coconut_tre_check_0 = False  #1199 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #1199 (line in Coconut source)
                    (ended,) = (ended + 1,)  #1199 (line in Coconut source)
                    continue  #1199 (line in Coconut source)
                else:  #1199 (line in Coconut source)
                    return _coconut_tail_call_of(taking)(ended + 1)  #1199 (line in Coconut source)
                return None  #1193 (line in Coconut source)

        _coconut_recursive_func_0 = taking  #1193 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(taking, None, lambda: {"int": lambda: int, "bool": lambda: bool})  #1193 (line in Coconut source)


        return _coconut_tail_call_of(unIO)(withAsync(giving(first), lambda a: withAsync(giving(second), lambda b: ((finally_)((finally_)(IO(lambda: taking(0) and (unIO(_wait(a)), unIO(_wait(b)), True)[2]), atomically(writeTVar(done, True))), stop)))))  # type: ignore  #1201 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(feed, None, lambda: {"_coconut": lambda: _coconut, "_coconut_typevar_A_11": lambda: _coconut_typevar_A_11, "_coconut_typevar_B_2": lambda: _coconut_typevar_B_2, "bool": lambda: bool})  #1184 (line in Coconut source)


    return _coconut_tail_call_of(Shell)(feed)  #1206 (line in Coconut source)


# Changing Shells:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_merged)  #1181 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #1212 (line in Coconut source)

@_coconut_tco  #1213 (line in Coconut source)
def cat(shells_: _coconut.typing.Iterable[Shell[_coconut_typevar_A_12]]) -> Shell[_coconut_typevar_A_12]:  #1212 (line in Coconut source)
    """cat :: [Shell a] -> Shell a -- one after another"""  #1213 (line in Coconut source)
    return _coconut_tail_call_of(Shell)(lambda step: all((asShell(s).feed(step) for s in shells_)))  #1214 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cat)  #1212 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #1217 (line in Coconut source)

@_coconut_tco  #1218 (line in Coconut source)
def _filtered(pred: _coconut.typing.Callable[[_coconut_typevar_A_13], bool], s: Shell[_coconut_typevar_A_13]) -> Shell[_coconut_typevar_A_13]:  #1217 (line in Coconut source)
    return _coconut_tail_call_of(Shell)(lambda step: asShell(s).feed(lambda x: step(x) if pred(x) else True))  #1218 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_filtered)  #1217 (line in Coconut source)


@_coconut_tco  #1221 (line in Coconut source)
def grep(p: AsPattern[T.Any], s: Shell[Line]) -> Shell[Line]:  #1221 (line in Coconut source)
    """grep :: Pattern a -> Shell Line -> Shell Line -- the lines that match (all of the line: use has for a part)"""  #1222 (line in Coconut source)
    return _coconut_tail_call_of(grepText)(p, s)  #1223 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(grep)  #1221 (line in Coconut source)


@_coconut_tco  #1226 (line in Coconut source)
def grepText(p: AsPattern[T.Any], s: Shell[str]) -> Shell[str]:  #1226 (line in Coconut source)
    """grepText :: Pattern a -> Shell Text -> Shell Text"""  #1227 (line in Coconut source)
    return _coconut_tail_call_of(_filtered)(_coconut_partial(_matches, asPattern(p)), s)  #1228 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(grepText)  #1226 (line in Coconut source)


def _replaced(p: Pattern[str], line: str) -> T.Iterator[str]:  #1231 (line in Coconut source)
    """The parts of a line, with what matches replaced."""  #1232 (line in Coconut source)

    def next_part(at: int) -> _coconut.typing.Optional[(_coconut.typing.Tuple[str, int])]:  #1234 (line in Coconut source)
        if at >= len(line):  #1235 (line in Coconut source)
            return None  #1236 (line in Coconut source)
        found = next(iter(p.run(line, at, len(line))), None)  #1237 (line in Coconut source)
        return (line[at], at + 1) if found is None else found  #1238 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(next_part, None, lambda: {"int": lambda: int, "_coconut": lambda: _coconut, "str": lambda: str})  #1234 (line in Coconut source)


    return iter(unfold(next_part, 0))  #1240 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_replaced)  #1231 (line in Coconut source)


@_coconut_tco  #1243 (line in Coconut source)
def sed(p: AsPattern[str], s: Shell[Line]) -> Shell[Line]:  #1243 (line in Coconut source)
    """
    sed :: Pattern Text -> Shell Line -> Shell Line
    -- replaces every part of the lines that matches by what the pattern
    --  gives: sed("cat" |> text |> fmap$(const("dog")), lines)
    """  #1248 (line in Coconut source)
    pattern = asPattern(p)  #1249 (line in Coconut source)
    if _matches(pattern, ""):  #1250 (line in Coconut source)
        return _coconut_tail_call_of(asShell)(die("sed: the given pattern matches the empty string"))  # type: ignore  #1251 (line in Coconut source)
    return _coconut_tail_call_of(asShell(s).__bind__)(  #1252 (line in Coconut source)
        lambda line: select(textToLines("".join(_replaced(pattern, line)))))  #1253 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sed)  #1243 (line in Coconut source)


@_coconut_tco  #1257 (line in Coconut source)
def _replacing(p: Pattern[str], s: Shell[Line]) -> Shell[Line]:  #1257 (line in Coconut source)
    """Replaces the whole of each line that matches."""  #1258 (line in Coconut source)
    return _coconut_tail_call_of(asShell(s).__bind__)(lambda line: select(textToLines(next(iter(_results(p, line)), line))))  #1259 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_replacing)  #1257 (line in Coconut source)


@_coconut_tco  #1262 (line in Coconut source)
def sedPrefix(p: AsPattern[str], s: Shell[Line]) -> Shell[Line]:  #1262 (line in Coconut source)
    """sedPrefix :: Pattern Text -> Shell Line -> Shell Line -- only at the start of the lines"""  #1263 (line in Coconut source)
    return _coconut_tail_call_of(_replacing)(asPattern(p) * chars, s)  #1264 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sedPrefix)  #1262 (line in Coconut source)


@_coconut_tco  #1267 (line in Coconut source)
def sedSuffix(p: AsPattern[str], s: Shell[Line]) -> Shell[Line]:  #1267 (line in Coconut source)
    """sedSuffix :: Pattern Text -> Shell Line -> Shell Line -- only at the end of the lines"""  #1268 (line in Coconut source)
    return _coconut_tail_call_of(_replacing)(chars * p, s)  #1269 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sedSuffix)  #1267 (line in Coconut source)


@_coconut_tco  #1272 (line in Coconut source)
def sedEntire(p: AsPattern[str], s: Shell[Line]) -> Shell[Line]:  #1272 (line in Coconut source)
    """sedEntire :: Pattern Text -> Shell Line -> Shell Line -- only whole lines"""  #1273 (line in Coconut source)
    return _coconut_tail_call_of(_replacing)(asPattern(p), s)  #1274 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sedEntire)  #1272 (line in Coconut source)


@_coconut_tco  #1277 (line in Coconut source)
def onFiles(change: _coconut.typing.Callable[[Shell[str]], Shell[str]], paths: Shell[str]) -> Shell[str]:  #1277 (line in Coconut source)
    """
    onFiles :: (Shell Text -> Shell Text) -> Shell FilePath -> Shell FilePath
    -- (which are all strs here)
    """  #1281 (line in Coconut source)
    return _coconut_tail_call_of(change)(paths)  #1282 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(onFiles)  #1277 (line in Coconut source)


@_coconut_tco  #1285 (line in Coconut source)
def _update(change: _coconut.typing.Callable[[Shell[Line]], Shell[Line]], file: str) -> IO[Unit]:  #1285 (line in Coconut source)
    @_coconut_tco  #1286 (line in Coconut source)
    def replacing(temporary: (_coconut.typing.Tuple[str, _IO.Handle])) -> IO[Unit]:  #1286 (line in Coconut source)
        path, handle = temporary  #1287 (line in Coconut source)
        return _coconut_tail_call_of(IO)(lambda: (  #1288 (line in Coconut source)
            unIO(outhandle(handle, change(input(file)))),  #1289 (line in Coconut source)
            handle.close(),  #1290 (line in Coconut source)
            unIO(copymod(file, path)),  #1291 (line in Coconut source)
            _move(path, file)  #1292 (line in Coconut source)
            )[-1])  #1293 (line in Coconut source)

    # (it's in the same directory, so that it can be moved in one step)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(replacing, None, lambda: {"_coconut": lambda: _coconut, "str": lambda: str, "_IO": lambda: _IO, "IO": lambda: IO, "Unit": lambda: Unit})  #1286 (line in Coconut source)


    return _coconut_tail_call_of(with_)(mktemp(takeDirectory(file), "turtle"), replacing)  #1296 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_update)  #1285 (line in Coconut source)


@_coconut_tco  #1299 (line in Coconut source)
def update(change: _coconut.typing.Callable[[Shell[Line]], Shell[Line]], file: str) -> IO[Unit]:  #1299 (line in Coconut source)
    """
    update :: MonadIO io => (Shell Line -> Shell Line) -> FilePath -> io ()
    -- changes the lines of a file; it's replaced when all of them are done
    """  #1303 (line in Coconut source)
    return _coconut_tail_call_of(_any_monad)(_update(change, file))  #1304 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(update)  #1299 (line in Coconut source)


@_coconut_tco  #1307 (line in Coconut source)
def inplace(p: AsPattern[str], file: str) -> IO[Unit]:  #1307 (line in Coconut source)
    """inplace :: MonadIO io => Pattern Text -> FilePath -> io () -- sed, for a file"""  #1308 (line in Coconut source)
    return _coconut_tail_call_of(update)(_coconut_partial(sed, p), file)  #1309 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inplace)  #1307 (line in Coconut source)


@_coconut_tco  #1312 (line in Coconut source)
def inplacePrefix(p: AsPattern[str], file: str) -> IO[Unit]:  #1312 (line in Coconut source)
    """inplacePrefix :: MonadIO io => Pattern Text -> FilePath -> io ()"""  #1313 (line in Coconut source)
    return _coconut_tail_call_of(update)(_coconut_partial(sedPrefix, p), file)  #1314 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inplacePrefix)  #1312 (line in Coconut source)


@_coconut_tco  #1317 (line in Coconut source)
def inplaceSuffix(p: AsPattern[str], file: str) -> IO[Unit]:  #1317 (line in Coconut source)
    """inplaceSuffix :: MonadIO io => Pattern Text -> FilePath -> io ()"""  #1318 (line in Coconut source)
    return _coconut_tail_call_of(update)(_coconut_partial(sedSuffix, p), file)  #1319 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inplaceSuffix)  #1317 (line in Coconut source)


@_coconut_tco  #1322 (line in Coconut source)
def inplaceEntire(p: AsPattern[str], file: str) -> IO[Unit]:  #1322 (line in Coconut source)
    """inplaceEntire :: MonadIO io => Pattern Text -> FilePath -> io ()"""  #1323 (line in Coconut source)
    return _coconut_tail_call_of(update)(_coconut_partial(sedEntire, p), file)  #1324 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inplaceEntire)  #1322 (line in Coconut source)


@_coconut_tco  #1327 (line in Coconut source)
def _forever(step: _coconut.typing.Callable[[Unit], bool]) -> bool:  #1327 (line in Coconut source)
    while True:  #1327 (line in Coconut source)
        if not step(()):  #1328 (line in Coconut source)
            return False  #1329 (line in Coconut source)
        try:  #1330 (line in Coconut source)
            _coconut_tre_check_0 = _forever is _coconut_recursive_func_1  #1330 (line in Coconut source)
        except _coconut.NameError:  #1330 (line in Coconut source)
            _coconut_tre_check_0 = False  #1330 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #1330 (line in Coconut source)
            continue  #1330 (line in Coconut source)
        else:  #1330 (line in Coconut source)
            return _coconut_tail_call_of(_forever)(step)  #1330 (line in Coconut source)
        return None  #1327 (line in Coconut source)



_coconut_recursive_func_1 = _forever  #1327 (line in Coconut source)
#: endless :: Shell ()
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_forever)  #1327 (line in Coconut source)


endless: Shell[Unit] = Shell(_forever)  #1334 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1334 (line in Coconut source)

#: yes :: Shell Line -- "y", again and again
yes: Shell[Line] = endless.__fmap__(const("y"))  #1337 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1337 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #1340 (line in Coconut source)

@_coconut_tco  #1341 (line in Coconut source)
def nl(s: Shell[_coconut_typevar_A_14]) -> Shell[(_coconut.typing.Tuple[int, _coconut_typevar_A_14])]:  #1340 (line in Coconut source)
    """nl :: Num n => Shell a -> Shell (n, a) -- numbered from 0"""  #1341 (line in Coconut source)
    return _coconut_tail_call_of(scanning)(0, lambda n, x: (n + 1, [(n, x),], True), s)  #1342 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nl)  #1340 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #1345 (line in Coconut source)

@_coconut_tco  #1346 (line in Coconut source)
def limit(n: int, s: Shell[_coconut_typevar_A_15]) -> Shell[_coconut_typevar_A_15]:  #1345 (line in Coconut source)
    """limit :: Int -> Shell a -> Shell a -- the first n values, without making any more of them"""  #1346 (line in Coconut source)
    if n > 0:  #1347 (line in Coconut source)
        return _coconut_tail_call_of(scanning)(1, lambda i, x: (i + 1, [x,], i < n), s)  #1347 (line in Coconut source)
    return _coconut_tail_call_of(Shell)(const(True))  #1347 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(limit)  #1345 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #1350 (line in Coconut source)

@_coconut_tco  #1351 (line in Coconut source)
def limitWhile(pred: _coconut.typing.Callable[[_coconut_typevar_A_16], bool], s: Shell[_coconut_typevar_A_16]) -> Shell[_coconut_typevar_A_16]:  #1350 (line in Coconut source)
    """limitWhile :: (a -> Bool) -> Shell a -> Shell a"""  #1351 (line in Coconut source)
    return _coconut_tail_call_of(scanning)((), lambda _, x: ((), [x,], True) if pred(x) else ((), [], False), s)  #1352 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(limitWhile)  #1350 (line in Coconut source)


if TYPE_CHECKING:  #1355 (line in Coconut source)
    def _from_cache(file: str, found: _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]) -> Maybe[T.Any]:  #1355 (line in Coconut source)
        """The value in a line of a cache."""  #1355 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((found,)))  #1358 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Maybe, _coconut.typing.cast(Maybe, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #1358 (line in Coconut source)
        if _coconut.isinstance(found, _coconut.abc.Sequence) and not _coconut.isinstance(found, (_coconut.str, _coconut.bytes)) and _coconut.len(found) == 1 and _coconut.bool():  #1358 (line in Coconut source)
            _coconut_case_item_0 = found[0]  # pyright: ignore[reportGeneralTypeIssues]  #1358 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #1358 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 2  #1358 (line in Coconut source)
            _coconut_case_item_1 = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #1358 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_1, _coconut_case_instance_1)  #1358 (line in Coconut source)
            _coconut_case_item_2 = _coconut_case_item_0[1]  # pyright: ignore[reportGeneralTypeIssues]  #1358 (line in Coconut source)
            assert _coconut_case_item_2 == ""  #1358 (line in Coconut source)
            x = _coconut_case_item_1  #1358 (line in Coconut source)
            return x  #1358 (line in Coconut source)
        raise OSError(f"cache: Invalid data stored in {show(file)}")  #1360 (line in Coconut source)


else:  #1355 (line in Coconut source)
    @_coconut_match_params('2 file, found', {"file": 'str', "found": '_coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]', "return": 'Maybe[T.Any]'})  #1355 (line in Coconut source)
    def _from_cache(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1355 (line in Coconut source)
        """The value in a line of a cache."""  #1355 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #1355 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1355 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1355 (line in Coconut source)
        if not _coconut_match_check_1:  #1358 (line in Coconut source)
            if _coconut_match_args_len == 2:  #1358 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1]  #1358 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_5) == 1):  #1358 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_temp_5[0]  #1358 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_6) == 2) and ((isinstance)(_coconut_match_temp_6[0], Maybe)) and (_coconut_match_temp_6[1] == ""):  #1358 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_6[0]  #1358 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1358 (line in Coconut source)
                            _coconut_match_check_1 = True  #1358 (line in Coconut source)
            if _coconut_match_check_1:  #1358 (line in Coconut source)
                x = _coconut_match_set_name_x  #1358 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #1358 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, [(x `isinstance` Maybe, "")])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1358 (line in Coconut source)

                return x  #1358 (line in Coconut source)

        if not _coconut_match_check_1:  #1359 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("file" not in _coconut_match_kwargs):  #1359 (line in Coconut source)
                _coconut_match_set_name_file = _coconut_match_args[0]  #1359 (line in Coconut source)
                if not _coconut_match_kwargs:  #1359 (line in Coconut source)
                    _coconut_match_check_1 = True  #1359 (line in Coconut source)
            if _coconut_match_check_1:  #1359 (line in Coconut source)
                file = _coconut_match_set_name_file  #1359 (line in Coconut source)

                raise OSError(f"cache: Invalid data stored in {show(file)}")  #1360 (line in Coconut source)



        if _coconut_match_check_1 is False:  #1355 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _from_cache', _coconut_match_args, _coconut_match_kwargs)  #1355 (line in Coconut source)




def _cached_lines(file: str) -> T.List[str]:  #1363 (line in Coconut source)
    with open(file, encoding="utf-8") as f:  #1364 (line in Coconut source)
        return f.read().splitlines()  #1365 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cached_lines)  #1363 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #1368 (line in Coconut source)

@_coconut_tco  #1373 (line in Coconut source)
def cache(file: str, s: Shell[_coconut_typevar_A_17]) -> Shell[_coconut_typevar_A_17]:  #1368 (line in Coconut source)
    """
    cache :: (Read a, Show a) => FilePath -> Shell a -> Shell a
    -- writes the values in a file, and only gets them from there if it's
    --  complete the next time
    """  #1373 (line in Coconut source)

    @_coconut_tco  #1375 (line in Coconut source)
    def feed(step: _coconut.typing.Callable[[_coconut_typevar_A_17], bool]) -> bool:  #1375 (line in Coconut source)
        cached: T.List[Maybe[_coconut_typevar_A_17]] = [  #1376 (line in Coconut source)
            _from_cache(file, reads(line)) for line in _cached_lines(file)  #1377 (line in Coconut source)
            ] if _os.path.isfile(file) else []  #1378 (line in Coconut source)
        if cached[-1:] == [nothing,]:  #1379 (line in Coconut source)
            return _coconut_tail_call_of(select([m.x for m in cached if (isinstance)(m, Just)]).feed)(step)  #1380 (line in Coconut source)
        with open(file, "w", encoding="utf-8") as f:  #1381 (line in Coconut source)
            finished = asShell(s).feed(lambda x: (f.write(show(Just(x)) + "\n"), step(x))[1])  #1382 (line in Coconut source)
            if finished:  #1383 (line in Coconut source)
                f.write(show(nothing) + "\n")  #1384 (line in Coconut source)
        return finished  #1385 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(feed, None, lambda: {"_coconut": lambda: _coconut, "_coconut_typevar_A_17": lambda: _coconut_typevar_A_17, "bool": lambda: bool})  #1375 (line in Coconut source)


    return _coconut_tail_call_of(Shell)(feed)  #1387 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cache)  #1368 (line in Coconut source)


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #1390 (line in Coconut source)

def _single(found: T.List[_coconut_typevar_A_18]) -> _coconut_typevar_A_18:  #1390 (line in Coconut source)
    if len(found) != 1:  #1391 (line in Coconut source)
        raise OSError(_format(  #1392 (line in Coconut source)
            "single: expected 1 line of input but there were " + d % " lines of input",  #1393 (line in Coconut source)
            len(found)))  #1394 (line in Coconut source)
    return found[0]  #1396 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_single)  #1390 (line in Coconut source)


_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #1399 (line in Coconut source)

@_coconut_tco  #1400 (line in Coconut source)
def single(s: Shell[_coconut_typevar_A_19]) -> IO[_coconut_typevar_A_19]:  #1399 (line in Coconut source)
    """single :: MonadIO io => Shell a -> io a -- the only value, or it's an error"""  #1400 (line in Coconut source)
    return _coconut_tail_call_of(fold(s, _F.list).__fmap__)(_single)  #1401 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(single)  #1399 (line in Coconut source)


_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #1404 (line in Coconut source)

@_coconut_tco  #1405 (line in Coconut source)
def uniq(s: Shell[_coconut_typevar_A_20]) -> Shell[_coconut_typevar_A_20]:  #1404 (line in Coconut source)
    """uniq :: Eq a => Shell a -> Shell a -- without repeating a value right after itself"""  #1405 (line in Coconut source)
    return _coconut_tail_call_of(uniqOn)(ident, s)  #1406 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uniq)  #1404 (line in Coconut source)


_coconut_typevar_A_21 = _coconut.typing.TypeVar("_coconut_typevar_A_21", infer_variance=True)  #1409 (line in Coconut source)

@_coconut_tco  #1410 (line in Coconut source)
def uniqOn(key: _coconut.typing.Callable[[_coconut_typevar_A_21], T.Any], s: Shell[_coconut_typevar_A_21]) -> Shell[_coconut_typevar_A_21]:  #1409 (line in Coconut source)
    """uniqOn :: Eq b => (a -> b) -> Shell a -> Shell a"""  #1410 (line in Coconut source)
    return _coconut_tail_call_of(uniqBy)(lambda x, y: key(x) == key(y), s)  #1411 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uniqOn)  #1409 (line in Coconut source)


_coconut_typevar_A_22 = _coconut.typing.TypeVar("_coconut_typevar_A_22", infer_variance=True)  #1414 (line in Coconut source)

@_coconut_tco  #1415 (line in Coconut source)
def uniqBy(same: _coconut.typing.Callable[[_coconut_typevar_A_22, _coconut_typevar_A_22], bool], s: Shell[_coconut_typevar_A_22]) -> Shell[_coconut_typevar_A_22]:  #1414 (line in Coconut source)
    """uniqBy :: (a -> a -> Bool) -> Shell a -> Shell a -- same gets a value and the one before it"""  #1415 (line in Coconut source)
    return _coconut_tail_call_of(scanning)(  #1416 (line in Coconut source)
        nothing,  #1417 (line in Coconut source)
        lambda last, x: (  #1418 (line in Coconut source)
            Just(x), [] if (isinstance)(last, Just) and same(x, last.x) else [x,], True),  #1419 (line in Coconut source)
        s)  #1421 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uniqBy)  #1414 (line in Coconut source)


_coconut_typevar_A_23 = _coconut.typing.TypeVar("_coconut_typevar_A_23", infer_variance=True)  #1425 (line in Coconut source)

@_coconut_tco  #1426 (line in Coconut source)
def nub(s: Shell[_coconut_typevar_A_23]) -> Shell[_coconut_typevar_A_23]:  #1425 (line in Coconut source)
    """nub :: Ord a => Shell a -> Shell a -- without repeating any value"""  #1426 (line in Coconut source)
    return _coconut_tail_call_of(nubOn)(ident, s)  #1427 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nub)  #1425 (line in Coconut source)


_coconut_typevar_A_24 = _coconut.typing.TypeVar("_coconut_typevar_A_24", infer_variance=True)  #1430 (line in Coconut source)

@_coconut_tco  #1431 (line in Coconut source)
def nubOn(key: _coconut.typing.Callable[[_coconut_typevar_A_24], T.Any], s: Shell[_coconut_typevar_A_24]) -> Shell[_coconut_typevar_A_24]:  #1430 (line in Coconut source)
    """nubOn :: Ord b => (a -> b) -> Shell a -> Shell a"""  #1431 (line in Coconut source)
    return _coconut_tail_call_of(Shell)(  #1432 (line in Coconut source)
        lambda step:  #1433 (line in Coconut source)
            (lambda seen: asShell(s).feed(lambda x: step(x) if _is_new(seen, key(x)) else True)  #1434 (line in Coconut source)
        )(set()))  #1435 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nubOn)  #1430 (line in Coconut source)


def _is_new(seen: T.Set[T.Any], x: T.Any) -> bool:  #1439 (line in Coconut source)
    before = len(seen)  #1440 (line in Coconut source)
    seen.add(x)  # NOQA (a set of everything so far, copied each time, would make long Shells slow)  #1441 (line in Coconut source)
    return len(seen) > before  #1442 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_new)  #1439 (line in Coconut source)


_coconut_typevar_A_25 = _coconut.typing.TypeVar("_coconut_typevar_A_25", infer_variance=True)  #1445 (line in Coconut source)

@_coconut_tco  #1446 (line in Coconut source)
def sort(s: Shell[_coconut_typevar_A_25]) -> IO[T.List[_coconut_typevar_A_25]]:  #1445 (line in Coconut source)
    """sort :: (Functor io, MonadIO io, Ord a) => Shell a -> io [a]"""  #1446 (line in Coconut source)
    return _coconut_tail_call_of(fold(s, _F.list).__fmap__)(sorted)  # type: ignore  #1447 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sort)  #1445 (line in Coconut source)


_coconut_typevar_A_26 = _coconut.typing.TypeVar("_coconut_typevar_A_26", infer_variance=True)  #1450 (line in Coconut source)

@_coconut_tco  #1451 (line in Coconut source)
def sortOn(key: _coconut.typing.Callable[[_coconut_typevar_A_26], T.Any], s: Shell[_coconut_typevar_A_26]) -> IO[T.List[_coconut_typevar_A_26]]:  #1450 (line in Coconut source)
    """sortOn :: (Functor io, MonadIO io, Ord b) => (a -> b) -> Shell a -> io [a]"""  #1451 (line in Coconut source)
    return _coconut_tail_call_of(fold(s, _F.list).__fmap__)(lambda xs: sorted(xs, key=key))  #1452 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sortOn)  #1450 (line in Coconut source)


_coconut_typevar_A_27 = _coconut.typing.TypeVar("_coconut_typevar_A_27", infer_variance=True)  #1455 (line in Coconut source)

@_coconut_tco  #1456 (line in Coconut source)
def sortBy(cmp: _coconut.typing.Callable[[_coconut_typevar_A_27, _coconut_typevar_A_27], Ordering], s: Shell[_coconut_typevar_A_27]) -> IO[T.List[_coconut_typevar_A_27]]:  #1455 (line in Coconut source)
    """sortBy :: (Functor io, MonadIO io) => (a -> a -> Ordering) -> Shell a -> io [a]"""  #1456 (line in Coconut source)
    return _coconut_tail_call_of(fold(s, _F.list).__fmap__)(_coconut_partial(_sort_by, cmp))  # type: ignore  #1457 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sortBy)  #1455 (line in Coconut source)


def _split_after(before: str, text: str) -> (_coconut.typing.Tuple[str, T.List[Line], bool]):  #1460 (line in Coconut source)
    *lines, rest = textToLines(before + text)  #1461 (line in Coconut source)
    return (rest, lines, True)  #1462 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_split_after)  #1460 (line in Coconut source)


@_coconut_tco  #1465 (line in Coconut source)
def toLines(s: Shell[str]) -> Shell[Line]:  #1465 (line in Coconut source)
    """toLines :: Shell Text -> Shell Line -- the lines of text that's in pieces"""  #1466 (line in Coconut source)
    return _coconut_tail_call_of(scanning)("", _split_after, s, lambda rest: [rest,])  #1467 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toLines)  #1465 (line in Coconut source)


_coconut_typevar_A_28 = _coconut.typing.TypeVar("_coconut_typevar_A_28", infer_variance=True)  #1470 (line in Coconut source)
class _coconut_union_WithHeader(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_28]):  #1470 (line in Coconut source)
    """
    data WithHeader a = Header a | Row a a
    -- the first value, or another one with the first before it
    """  #1474 (line in Coconut source)
    __slots__ = ()  #1470 (line in Coconut source)
    if TYPE_CHECKING:  #1470 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_WithHeader[_coconut.typing.Any]], ...]]'  #1470 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_WithHeader[_coconut.typing.Any]]]'  #1470 (line in Coconut source)
    else:  #1470 (line in Coconut source)
        _coconut_union_variants = ('Header', 'Row')  #1470 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_WithHeader = _coconut.class_named(_coconut_py_str('WithHeader'))(_coconut_union_WithHeader)  #1470 (line in Coconut source)
if TYPE_CHECKING:  #1475 (line in Coconut source)
    class _coconut_data_fields_Header(_coconut.typing.Tuple['_coconut_typevar_A_28'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_28]):  #1475 (line in Coconut source)
        __match_args__ = ('value',)  #1475 (line in Coconut source)
        def __new__(cls, value: '_coconut_typevar_A_28'):  #1475 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #1475 (line in Coconut source)
        @_coconut.property  #1475 (line in Coconut source)
        def value(self) -> '_coconut_typevar_A_28':  #1475 (line in Coconut source)
            raise _coconut.NotImplementedError()  #1475 (line in Coconut source)
else:  #1475 (line in Coconut source)
    class _coconut_data_fields_Header(_coconut.NamedTuple("Header", [("value", '_coconut_typevar_A_28')]), _coconut.typing.Generic[_coconut_typevar_A_28]):  #1475 (line in Coconut source)
        __slots__ = ()  #1475 (line in Coconut source)
class Header(_coconut_union_WithHeader[_coconut_typevar_A_28], _coconut_data_fields_Header[_coconut_typevar_A_28], _coconut.union_variant):  #1475 (line in Coconut source)
    __slots__ = ()  #1475 (line in Coconut source)
    _coconut_is_data = True  #1475 (line in Coconut source)
    __match_args__ = ('value',)  #1475 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1475 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1475 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1475 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1475 (line in Coconut source)
    def __eq__(self, other):  #1475 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #1475 (line in Coconut source)
    def __hash__(self):  #1475 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #1475 (line in Coconut source)
    if not TYPE_CHECKING:  #1475 (line in Coconut source)
        value: _coconut_typevar_A_28  #1475 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1475 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1475 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1475 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1475 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1475 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value,) = _coconut.data_field_getters(1)  #1475 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1475 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value',))  #1475 (line in Coconut source)
if TYPE_CHECKING:  #1476 (line in Coconut source)
    class _coconut_data_fields_Row(_coconut.typing.Tuple['_coconut_typevar_A_28', '_coconut_typevar_A_28'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_28]):  #1476 (line in Coconut source)
        __match_args__ = ('first', 'value')  #1476 (line in Coconut source)
        def __new__(cls, first: '_coconut_typevar_A_28', value: '_coconut_typevar_A_28'):  #1476 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #1476 (line in Coconut source)
        @_coconut.property  #1476 (line in Coconut source)
        def first(self) -> '_coconut_typevar_A_28':  #1476 (line in Coconut source)
            raise _coconut.NotImplementedError()  #1476 (line in Coconut source)
        @_coconut.property  #1476 (line in Coconut source)
        def value(self) -> '_coconut_typevar_A_28':  #1476 (line in Coconut source)
            raise _coconut.NotImplementedError()  #1476 (line in Coconut source)
else:  #1476 (line in Coconut source)
    class _coconut_data_fields_Row(_coconut.NamedTuple("Row", [("first", '_coconut_typevar_A_28'), ("value", '_coconut_typevar_A_28')]), _coconut.typing.Generic[_coconut_typevar_A_28]):  #1476 (line in Coconut source)
        __slots__ = ()  #1476 (line in Coconut source)
class Row(_coconut_union_WithHeader[_coconut_typevar_A_28], _coconut_data_fields_Row[_coconut_typevar_A_28], _coconut.union_variant):  #1476 (line in Coconut source)
    __slots__ = ()  #1476 (line in Coconut source)
    _coconut_is_data = True  #1476 (line in Coconut source)
    __match_args__ = ('first', 'value')  #1476 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1476 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1476 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1476 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1476 (line in Coconut source)
    def __eq__(self, other):  #1476 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #1476 (line in Coconut source)
    def __hash__(self):  #1476 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #1476 (line in Coconut source)
    if not TYPE_CHECKING:  #1476 (line in Coconut source)
        first: _coconut_typevar_A_28  #1476 (line in Coconut source)
        value: _coconut_typevar_A_28  #1476 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1476 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1476 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1476 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1476 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1476 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (first, value,) = _coconut.data_field_getters(2)  #1476 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1476 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('first', 'value'))  #1476 (line in Coconut source)


if TYPE_CHECKING:  #1470 (line in Coconut source)
    WithHeader: _coconut.typing.TypeAlias = _coconut.typing.Union[Header[_coconut_typevar_A_28], Row[_coconut_typevar_A_28]]  #1470 (line in Coconut source)
else:  #1470 (line in Coconut source)
    _coconut_union_WithHeader.__union_variants__ = (Header, Row)  #1470 (line in Coconut source)
    _coconut_union_WithHeader.__union__ = _coconut_union_WithHeader  #1470 (line in Coconut source)
    WithHeader = _coconut_union_WithHeader  #1470 (line in Coconut source)

_coconut_typevar_A_29 = _coconut.typing.TypeVar("_coconut_typevar_A_29", infer_variance=True)  #1479 (line in Coconut source)

@_coconut_tco  #1480 (line in Coconut source)
def header(s: Shell[_coconut_typevar_A_29]) -> Shell[WithHeader[_coconut_typevar_A_29]]:  #1479 (line in Coconut source)
    """header :: Shell a -> Shell (WithHeader a)"""  #1480 (line in Coconut source)
    return _coconut_tail_call_of(scanning)(nothing, _with_header, s)  #1481 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(header)  #1479 (line in Coconut source)


if TYPE_CHECKING:  #1484 (line in Coconut source)
    _coconut_typevar_A_30 = _coconut.typing.TypeVar("_coconut_typevar_A_30", infer_variance=True)  #1484 (line in Coconut source)
    def _with_header(first: Maybe[_coconut_typevar_A_30], x: _coconut_typevar_A_30) -> (_coconut.typing.Tuple[Maybe[_coconut_typevar_A_30], T.List[WithHeader[_coconut_typevar_A_30]], bool]):  #1484 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #1486 (line in Coconut source)
        if _coconut.isinstance(first, Just):  #1486 (line in Coconut source)
            _coconut_case_first_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(first))[0]  #1486 (line in Coconut source)
            return (Just(_coconut_case_first_0), [Row(_coconut_case_first_0, x),], True)  #1486 (line in Coconut source)
        return (Just(x), [Header(x),], True)  #1487 (line in Coconut source)


else:  #1484 (line in Coconut source)
    @_coconut_match_params('1 first, x')  #1484 (line in Coconut source)
    def _with_header(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1484 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #1484 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1484 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1484 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #1484 (line in Coconut source)
        if not _coconut_match_check_2:  #1486 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1486 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #1486 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0]  #1486 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #1486 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_7, Just):  #1486 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_7, Just, 'Just', 1)  # type: _coconut_matched_fields  #1486 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_8  #1486 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #1486 (line in Coconut source)
                        _coconut_match_set_name_first = _coconut_match_temp_9[0]  #1486 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1486 (line in Coconut source)
                            _coconut_match_check_2 = True  #1486 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #1486 (line in Coconut source)
                        _coconut_match_check_2 = None  #1486 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_7, Just, 'Just', 1, ())  #1486 (line in Coconut source)
            if _coconut_match_check_2:  #1486 (line in Coconut source)
                first = _coconut_match_set_name_first  #1486 (line in Coconut source)
                x = _coconut_match_set_name_x  #1486 (line in Coconut source)

                return (Just(first), [Row(first, x),], True)  #1486 (line in Coconut source)

        if not _coconut_match_check_2:  #1487 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #1487 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #1487 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #1487 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_10  #1487 (line in Coconut source)
                if not _coconut_match_kwargs:  #1487 (line in Coconut source)
                    _coconut_match_check_2 = True  #1487 (line in Coconut source)
            if _coconut_match_check_2:  #1487 (line in Coconut source)
                x = _coconut_match_set_name_x  #1487 (line in Coconut source)

                return (Just(x), [Header(x),], True)  #1487 (line in Coconut source)



        if not _coconut_match_check_2:  #1484 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _with_header[A]', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_0)  #1484 (line in Coconut source)




def cut(p: AsPattern[T.Any], text: str) -> T.List[str]:  #1490 (line in Coconut source)
    """cut :: Pattern a -> Text -> [Text] -- what's between the parts that match"""  #1491 (line in Coconut source)
    pattern = asPattern(p)  #1492 (line in Coconut source)

    def next_field(start: _coconut.typing.Optional[int]) -> _coconut.typing.Optional[(_coconut.typing.Tuple[str, _coconut.typing.Optional[int]])]:  #1494 (line in Coconut source)
        if start is None:  #1495 (line in Coconut source)
            return None  #1496 (line in Coconut source)
        separators = (  #1497 (line in Coconut source)
            (at, after)  #1498 (line in Coconut source)
            for at in range(start, len(text) + 1)  #1499 (line in Coconut source)
            for _, after in _coconut_iter_getitem(pattern.run(text, at, len(text)), _coconut.slice(None, 1)))  #1500 (line in Coconut source)
        at, after = next(((i, j) for i, j in separators if j > i), (len(text), None))  #1502 (line in Coconut source)
        return (text[start:at], after)  #1503 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(next_field, None, lambda: {"_coconut": lambda: _coconut, "int": lambda: int, "str": lambda: str})  #1494 (line in Coconut source)


    return list(unfold(next_field, 0))  #1505 (line in Coconut source)


#: countChars :: Integral n => Fold Line n -- counting the newlines too
if not TYPE_CHECKING: _coconut_lazy_annotate_def(cut)  #1490 (line in Coconut source)


countChars: Fold[Line, int] = premap(lambda line: len(line) + 1, _F.sum)  #1509 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1509 (line in Coconut source)

#: countWords :: Integral n => Fold Line n
countWords: Fold[Line, int] = premap(lambda line: len(line.split()), _F.sum)  #1512 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1512 (line in Coconut source)

#: countLines :: Integral n => Fold Line n
countLines: Fold[Line, int] = genericLength  #1515 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1515 (line in Coconut source)


__all__ = ["_coconut_op_U2e_U26_U26_U2e", "_coconut_op_U2e_U7c_U7c_U2e",  #1518 (line in Coconut source)
    "echo",  #1521 (line in Coconut source)
    "err",  #1522 (line in Coconut source)
    "readline",  #1523 (line in Coconut source)
    "inhandle",  #1524 (line in Coconut source)
    "stdin",  #1525 (line in Coconut source)
    "input",  #1526 (line in Coconut source)
    "stdout",  #1527 (line in Coconut source)
    "stderr",  #1528 (line in Coconut source)
    "outhandle",  #1529 (line in Coconut source)
    "output",  #1530 (line in Coconut source)
    "append",  #1531 (line in Coconut source)
    "strict",  #1532 (line in Coconut source)
    "arguments",  #1533 (line in Coconut source)
    "export",  #1534 (line in Coconut source)
    "unset",  #1535 (line in Coconut source)
    "need",  #1536 (line in Coconut source)
    "env",  #1537 (line in Coconut source)
    "hostname",  #1538 (line in Coconut source)
    "cd",  #1539 (line in Coconut source)
    "pwd",  #1540 (line in Coconut source)
    "home",  #1541 (line in Coconut source)
    "pushd",  #1542 (line in Coconut source)
    "readlink",  #1543 (line in Coconut source)
    "realpath",  #1544 (line in Coconut source)
    "ls",  #1545 (line in Coconut source)
    "lstree",  #1546 (line in Coconut source)
    "lsif",  #1547 (line in Coconut source)
    "lsdepth",  #1548 (line in Coconut source)
    "find",  #1549 (line in Coconut source)
    "findtree",  #1550 (line in Coconut source)
    "mv",  #1551 (line in Coconut source)
    "mkdir",  #1552 (line in Coconut source)
    "mktree",  #1553 (line in Coconut source)
    "cp",  #1554 (line in Coconut source)
    "symlink",  #1555 (line in Coconut source)
    "isNotSymbolicLink",  #1556 (line in Coconut source)
    "cptree",  #1557 (line in Coconut source)
    "cptreeL",  #1558 (line in Coconut source)
    "rm",  #1559 (line in Coconut source)
    "rmdir",  #1560 (line in Coconut source)
    "rmtree",  #1561 (line in Coconut source)
    "testfile",  #1562 (line in Coconut source)
    "testdir",  #1563 (line in Coconut source)
    "testpath",  #1564 (line in Coconut source)
    "touch",  #1565 (line in Coconut source)
    "readonly",  #1566 (line in Coconut source)
    "writeonly",  #1567 (line in Coconut source)
    "appendonly",  #1568 (line in Coconut source)
    "mktempdir",  #1569 (line in Coconut source)
    "mktemp",  #1570 (line in Coconut source)
    "mktempfile",  #1571 (line in Coconut source)
    "Permissions",  #1572 (line in Coconut source)
    "chmod",  #1573 (line in Coconut source)
    "getmod",  #1574 (line in Coconut source)
    "setmod",  #1575 (line in Coconut source)
    "copymod",  #1576 (line in Coconut source)
    "readable",  #1577 (line in Coconut source)
    "nonreadable",  #1578 (line in Coconut source)
    "writable",  #1579 (line in Coconut source)
    "nonwritable",  #1580 (line in Coconut source)
    "executable",  #1581 (line in Coconut source)
    "nonexecutable",  #1582 (line in Coconut source)
    "ooo",  #1583 (line in Coconut source)
    "roo",  #1584 (line in Coconut source)
    "owo",  #1585 (line in Coconut source)
    "oox",  #1586 (line in Coconut source)
    "rwo",  #1587 (line in Coconut source)
    "rox",  #1588 (line in Coconut source)
    "owx",  #1589 (line in Coconut source)
    "rwx",  #1590 (line in Coconut source)
    "date",  #1591 (line in Coconut source)
    "datefile",  #1592 (line in Coconut source)
    "time",  #1593 (line in Coconut source)
    "sleep",  #1594 (line in Coconut source)
    "stat",  #1595 (line in Coconut source)
    "lstat",  #1596 (line in Coconut source)
    "fileSize",  #1597 (line in Coconut source)
    "accessTime",  #1598 (line in Coconut source)
    "modificationTime",  #1599 (line in Coconut source)
    "statusChangeTime",  #1600 (line in Coconut source)
    "isBlockDevice",  #1601 (line in Coconut source)
    "isCharacterDevice",  #1602 (line in Coconut source)
    "isNamedPipe",  #1603 (line in Coconut source)
    "isRegularFile",  #1604 (line in Coconut source)
    "isDirectory",  #1605 (line in Coconut source)
    "isSymbolicLink",  #1606 (line in Coconut source)
    "isSocket",  #1607 (line in Coconut source)
    "cmin",  #1608 (line in Coconut source)
    "cmax",  #1609 (line in Coconut source)
    "Size",  #1610 (line in Coconut source)
    "B",  #1611 (line in Coconut source)
    "KB",  #1612 (line in Coconut source)
    "MB",  #1613 (line in Coconut source)
    "GB",  #1614 (line in Coconut source)
    "TB",  #1615 (line in Coconut source)
    "KiB",  #1616 (line in Coconut source)
    "MiB",  #1617 (line in Coconut source)
    "GiB",  #1618 (line in Coconut source)
    "TiB",  #1619 (line in Coconut source)
    "bytes",  #1620 (line in Coconut source)
    "kilobytes",  #1621 (line in Coconut source)
    "megabytes",  #1622 (line in Coconut source)
    "gigabytes",  #1623 (line in Coconut source)
    "terabytes",  #1624 (line in Coconut source)
    "kibibytes",  #1625 (line in Coconut source)
    "mebibytes",  #1626 (line in Coconut source)
    "gibibytes",  #1627 (line in Coconut source)
    "tebibytes",  #1628 (line in Coconut source)
    "sz",  #1629 (line in Coconut source)
    "du",  #1630 (line in Coconut source)
    "whichAll",  #1631 (line in Coconut source)
    "which",  #1632 (line in Coconut source)
    "exit",  #1633 (line in Coconut source)
    "die",  #1634 (line in Coconut source)
    "ProcFailed",  #1635 (line in Coconut source)
    "ShellFailed",  #1636 (line in Coconut source)
    "system",  #1637 (line in Coconut source)
    "systemStrict",  #1638 (line in Coconut source)
    "systemStrictWithErr",  #1639 (line in Coconut source)
    "stream",  #1640 (line in Coconut source)
    "streamWithErr",  #1641 (line in Coconut source)
    "proc",  #1642 (line in Coconut source)
    "shell",  #1643 (line in Coconut source)
    "procs",  #1644 (line in Coconut source)
    "shells",  #1645 (line in Coconut source)
    "inproc",  #1646 (line in Coconut source)
    "inshell",  #1647 (line in Coconut source)
    "inprocWithErr",  #1648 (line in Coconut source)
    "inshellWithErr",  #1649 (line in Coconut source)
    "procStrict",  #1650 (line in Coconut source)
    "shellStrict",  #1651 (line in Coconut source)
    "procStrictWithErr",  #1652 (line in Coconut source)
    "shellStrictWithErr",  #1653 (line in Coconut source)
    "fork",  #1654 (line in Coconut source)
    "wait",  #1655 (line in Coconut source)
    "parallel",  #1656 (line in Coconut source)
    "paste",  #1657 (line in Coconut source)
    "cat",  #1658 (line in Coconut source)
    "grep",  #1659 (line in Coconut source)
    "grepText",  #1660 (line in Coconut source)
    "sed",  #1661 (line in Coconut source)
    "sedPrefix",  #1662 (line in Coconut source)
    "sedSuffix",  #1663 (line in Coconut source)
    "sedEntire",  #1664 (line in Coconut source)
    "onFiles",  #1665 (line in Coconut source)
    "update",  #1666 (line in Coconut source)
    "inplace",  #1667 (line in Coconut source)
    "inplacePrefix",  #1668 (line in Coconut source)
    "inplaceSuffix",  #1669 (line in Coconut source)
    "inplaceEntire",  #1670 (line in Coconut source)
    "endless",  #1671 (line in Coconut source)
    "yes",  #1672 (line in Coconut source)
    "nl",  #1673 (line in Coconut source)
    "limit",  #1674 (line in Coconut source)
    "limitWhile",  #1675 (line in Coconut source)
    "cache",  #1676 (line in Coconut source)
    "single",  #1677 (line in Coconut source)
    "uniq",  #1678 (line in Coconut source)
    "uniqOn",  #1679 (line in Coconut source)
    "uniqBy",  #1680 (line in Coconut source)
    "nub",  #1681 (line in Coconut source)
    "nubOn",  #1682 (line in Coconut source)
    "sort",  #1683 (line in Coconut source)
    "sortOn",  #1684 (line in Coconut source)
    "sortBy",  #1685 (line in Coconut source)
    "toLines",  #1686 (line in Coconut source)
    "WithHeader",  #1687 (line in Coconut source)
    "header",  #1688 (line in Coconut source)
    "cut",  #1689 (line in Coconut source)
    "countChars",  #1690 (line in Coconut source)
    "countWords",  #1691 (line in Coconut source)
    "countLines",  #1692 (line in Coconut source)
    "AsPattern",  #1693 (line in Coconut source)
    "FileStatus",  #1694 (line in Coconut source)
    "Header",  #1695 (line in Coconut source)
    "Row",  #1696 (line in Coconut source)
    "readTextFile",  #1697 (line in Coconut source)
    "writeTextFile"]  #1698 (line in Coconut source)
