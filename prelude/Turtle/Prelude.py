#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xfd55d653

# Compiled with Coconut version 3.4.0-post_dev75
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
from prelude.base.show import show  #42 (line in Coconut source)
from prelude.base.types import Either  #43 (line in Coconut source)
from prelude.base.types import Just  #43 (line in Coconut source)
from prelude.base.types import Left  #43 (line in Coconut source)
from prelude.base.types import Maybe  #43 (line in Coconut source)
from prelude.base.types import Ordering  #43 (line in Coconut source)
from prelude.base.types import Right  #43 (line in Coconut source)
from prelude.base.types import Unit  #43 (line in Coconut source)
from prelude.base.types import nothing  #43 (line in Coconut source)
from prelude.Control.Concurrent import threadDelay as _threadDelay  #44 (line in Coconut source)
from prelude.Control.Concurrent.Async import Async  #45 (line in Coconut source)
from prelude.Control.Concurrent.Async import async_  #45 (line in Coconut source)
from prelude.Control.Concurrent.Async import cancelMany  #45 (line in Coconut source)
from prelude.Control.Concurrent.Async import poll  #45 (line in Coconut source)
from prelude.Control.Concurrent.Async import waitSTM  #45 (line in Coconut source)
from prelude.Control.Concurrent.Async import withAsync  #45 (line in Coconut source)
from prelude.Control.Concurrent.Async import wait as _wait  #53 (line in Coconut source)
from prelude.Control.Concurrent.STM import TMVar  #54 (line in Coconut source)
from prelude.Control.Concurrent.STM import TVar  #54 (line in Coconut source)
from prelude.Control.Concurrent.STM import atomically  #54 (line in Coconut source)
from prelude.Control.Concurrent.STM import newEmptyTMVarIO  #54 (line in Coconut source)
from prelude.Control.Concurrent.STM import newTVarIO  #54 (line in Coconut source)
from prelude.Control.Concurrent.STM import orElse  #54 (line in Coconut source)
from prelude.Control.Concurrent.STM import putTMVar  #54 (line in Coconut source)
from prelude.Control.Concurrent.STM import readTVar  #54 (line in Coconut source)
from prelude.Control.Concurrent.STM import takeTMVar  #54 (line in Coconut source)
from prelude.Control.Concurrent.STM import writeTVar  #54 (line in Coconut source)
from prelude.Control.Concurrent.STM import retry as _retry  #66 (line in Coconut source)
from prelude.Control.Exception import bracket  #67 (line in Coconut source)
from prelude.Control.Exception import finally_  #67 (line in Coconut source)
from prelude.Control.Foldl import Fold  #68 (line in Coconut source)
from prelude.Control.Foldl import genericLength  #68 (line in Coconut source)
from prelude.Control.Foldl import premap  #68 (line in Coconut source)
from prelude.Control.Monad.Managed import Managed  #69 (line in Coconut source)
from prelude.Control.Monad.Managed import managed  #69 (line in Coconut source)
from prelude.Control.Monad.Managed import managed_  #69 (line in Coconut source)
from prelude.Control.Monad.Managed import using  #69 (line in Coconut source)
from prelude.Control.Monad.Managed import with_  #69 (line in Coconut source)
from prelude.Data.Time.Clock import NominalDiffTime  #70 (line in Coconut source)
from prelude.Data.Time.Clock import secondsToNominalDiffTime  #70 (line in Coconut source)
from prelude.System.Exit import ExitCode  #71 (line in Coconut source)
from prelude.System.Exit import ExitFailure  #71 (line in Coconut source)
from prelude.System.Exit import ExitSuccess  #71 (line in Coconut source)
from prelude.System.Exit import exitWith  #71 (line in Coconut source)
from prelude.System.FilePath import combine  #72 (line in Coconut source)
from prelude.System.FilePath import dropTrailingPathSeparator  #72 (line in Coconut source)
from prelude.System.FilePath import takeDirectory  #72 (line in Coconut source)
from prelude.System.IO import AppendMode  #73 (line in Coconut source)
from prelude.System.IO import IOMode  #73 (line in Coconut source)
from prelude.System.IO import ReadMode  #73 (line in Coconut source)
from prelude.System.IO import WriteMode  #73 (line in Coconut source)
from prelude.System.IO import hClose  #73 (line in Coconut source)
from prelude.System.IO import withFile  #73 (line in Coconut source)
from prelude.Data.List import sortBy as _sort_by  #74 (line in Coconut source)
from prelude.Text.Read import reads  #75 (line in Coconut source)
from prelude.Turtle.Format import Format  #76 (line in Coconut source)
from prelude.Turtle.Format import d  #76 (line in Coconut source)
from prelude.Turtle.Format import makeFormat  #76 (line in Coconut source)
from prelude.Turtle.Format import format as _format  #77 (line in Coconut source)
from prelude.Turtle.Internal import readTextFile  # NOQA (re-exported)  #78 (line in Coconut source)
from prelude.Turtle.Internal import stripPrefix as _strip_prefix  # NOQA (re-exported)  #78 (line in Coconut source)
from prelude.Turtle.Internal import writeTextFile  # NOQA (re-exported)  #78 (line in Coconut source)
from prelude.Turtle.Line import Line  #79 (line in Coconut source)
from prelude.Turtle.Line import linesToText  #79 (line in Coconut source)
from prelude.Turtle.Line import textToLines  #79 (line in Coconut source)
from prelude.Turtle.Pattern import Pattern  #80 (line in Coconut source)
from prelude.Turtle.Pattern import _results  #80 (line in Coconut source)
from prelude.Turtle.Pattern import asPattern  #80 (line in Coconut source)
from prelude.Turtle.Pattern import chars  #80 (line in Coconut source)
from prelude.Turtle.Pattern import matches as _matches  #81 (line in Coconut source)
from prelude.Turtle.Shell import Shell  #82 (line in Coconut source)
from prelude.Turtle.Shell import asShell  #82 (line in Coconut source)
from prelude.Turtle.Shell import fold  #82 (line in Coconut source)
from prelude.Turtle.Shell import scanning  #82 (line in Coconut source)
from prelude.Turtle.Shell import select  #82 (line in Coconut source)
from prelude.Turtle.Shell import sh  #82 (line in Coconut source)
import prelude.Control.Foldl as _F  #83 (line in Coconut source)
import prelude.System.Directory as _D  #84 (line in Coconut source)
import prelude.System.Environment as _E  #85 (line in Coconut source)
import prelude.System.IO as _IO  #86 (line in Coconut source)
import prelude.System.IO.Temp as _Temp  #87 (line in Coconut source)
import prelude.System.Process as _P  #88 (line in Coconut source)




#: a Pattern, or a str that stands for itself
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #96 (line in Coconut source)
if TYPE_CHECKING:  #96 (line in Coconut source)
    AsPattern = _coconut.TypeAliasType("AsPattern", '_coconut.typing.Union[Pattern[_coconut_typevar_A_0], str]', type_params=(_coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  #96 (line in Coconut source)
else:  #96 (line in Coconut source)
    AsPattern = _coconut_type_alias('AsPattern', '_coconut.typing.Union[Pattern[_coconut_typevar_A_0], str]', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #96 (line in Coconut source)



_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #99 (line in Coconut source)

@_coconut_tco  #100 (line in Coconut source)
def _io(thunk: _coconut.typing.Callable[[], _coconut_typevar_A_1]) -> IO[_coconut_typevar_A_1]:  #99 (line in Coconut source)
    """What a thunk does, in any monad that can do I/O."""  #100 (line in Coconut source)
    return _coconut_tail_call_of(liftIO)(IO(thunk))  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_io)  #99 (line in Coconut source)


@_coconut_tco  #104 (line in Coconut source)
def _unit(thunk: _coconut.typing.Callable[[], object]) -> IO[Unit]:  #104 (line in Coconut source)
    return _coconut_tail_call_of(_io)(lambda: (thunk(), ())[1])  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unit)  #104 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #107 (line in Coconut source)

@_coconut_tco  #107 (line in Coconut source)
def _any_monad(io: IO[_coconut_typevar_A_2]) -> IO[_coconut_typevar_A_2]:  #107 (line in Coconut source)
    return _coconut_tail_call_of(liftIO)(io)  #107 (line in Coconut source)


# Lines:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_any_monad)  #107 (line in Coconut source)


@_coconut_tco  #113 (line in Coconut source)
def echo(line: Line) -> IO[Unit]:  #113 (line in Coconut source)
    """echo :: MonadIO io => Line -> io ()"""  #114 (line in Coconut source)
    return _coconut_tail_call_of(_unit)(lambda: print(line))  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(echo)  #113 (line in Coconut source)


@_coconut_tco  #118 (line in Coconut source)
def err(line: Line) -> IO[Unit]:  #118 (line in Coconut source)
    """err :: MonadIO io => Line -> io () -- to stderr"""  #119 (line in Coconut source)
    return _coconut_tail_call_of(_any_monad)(_IO.hPutStrLn(_IO.stderr, line))  #120 (line in Coconut source)


#: readline :: MonadIO io => io (Maybe Line) -- from stdin, unless it's at its end
if not TYPE_CHECKING: _coconut_lazy_annotate_def(err)  #118 (line in Coconut source)


readline: IO[Maybe[Line]] = _io(lambda: next((map)(Just, _lines_of(_IO.stdin)), nothing))  #124 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #124 (line in Coconut source)


def _lines_of(handle: T.Any) -> T.Iterator[Line]:  #127 (line in Coconut source)
    return (map)(((lambda _coconut_obj: _coconut_obj.removesuffix("\n")) if TYPE_CHECKING else _coconut.operator.methodcaller("removesuffix", "\n")), iter(handle.readline, ""))  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lines_of)  #127 (line in Coconut source)


@_coconut_tco  #131 (line in Coconut source)
def inhandle(handle: _IO.Handle) -> Shell[Line]:  #131 (line in Coconut source)
    """inhandle :: Handle -> Shell Line -- until its end"""  #132 (line in Coconut source)
    return _coconut_tail_call_of(Shell)(lambda step: all(map(step, _lines_of(handle))))  #133 (line in Coconut source)


#: stdin :: Shell Line
if not TYPE_CHECKING: _coconut_lazy_annotate_def(inhandle)  #131 (line in Coconut source)


stdin: Shell[Line] = inhandle(_IO.stdin)  #137 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #137 (line in Coconut source)


@_coconut_tco  #140 (line in Coconut source)
def input(file: str) -> Shell[Line]:  #140 (line in Coconut source)
    """input :: FilePath -> Shell Line -- the lines of a file"""  #141 (line in Coconut source)
    return _coconut_tail_call_of(asShell(readonly(file)).__bind__)(inhandle)  # type: ignore  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(input)  #140 (line in Coconut source)


@_coconut_tco  #145 (line in Coconut source)
def stdout(s: Shell[Line]) -> IO[Unit]:  #145 (line in Coconut source)
    """stdout :: MonadIO io => Shell Line -> io ()"""  #146 (line in Coconut source)
    return _coconut_tail_call_of(sh)(asShell(s).__bind__(echo))  # type: ignore  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stdout)  #145 (line in Coconut source)


@_coconut_tco  #150 (line in Coconut source)
def stderr(s: Shell[Line]) -> IO[Unit]:  #150 (line in Coconut source)
    """stderr :: MonadIO io => Shell Line -> io ()"""  #151 (line in Coconut source)
    return _coconut_tail_call_of(sh)(asShell(s).__bind__(err))  # type: ignore  #152 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stderr)  #150 (line in Coconut source)


@_coconut_tco  #155 (line in Coconut source)
def outhandle(handle: _IO.Handle, s: Shell[Line]) -> IO[Unit]:  #155 (line in Coconut source)
    """outhandle :: MonadIO io => Handle -> Shell Line -> io ()"""  #156 (line in Coconut source)
    return _coconut_tail_call_of(sh)(asShell(s).__fmap__(lambda line: handle.write(line + "\n")))  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(outhandle)  #155 (line in Coconut source)


@_coconut_tco  #160 (line in Coconut source)
def _writing(mode: IOMode, file: str, s: Shell[Line]) -> IO[Unit]:  #160 (line in Coconut source)
    return _coconut_tail_call_of(_any_monad)(withFile(file, mode, lambda handle: asIO(outhandle(handle, s))))  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_writing)  #160 (line in Coconut source)


@_coconut_tco  #164 (line in Coconut source)
def output(file: str, s: Shell[Line]) -> IO[Unit]:  #164 (line in Coconut source)
    """output :: MonadIO io => FilePath -> Shell Line -> io ()"""  #165 (line in Coconut source)
    return _coconut_tail_call_of(_writing)(WriteMode(), file, s)  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(output)  #164 (line in Coconut source)


@_coconut_tco  #169 (line in Coconut source)
def append(file: str, s: Shell[Line]) -> IO[Unit]:  #169 (line in Coconut source)
    """append :: MonadIO io => FilePath -> Shell Line -> io ()"""  #170 (line in Coconut source)
    return _coconut_tail_call_of(_writing)(AppendMode(), file, s)  #171 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(append)  #169 (line in Coconut source)


@_coconut_tco  #174 (line in Coconut source)
def strict(s: Shell[Line]) -> IO[str]:  #174 (line in Coconut source)
    """strict :: MonadIO io => Shell Line -> io Text -- all of the lines"""  #175 (line in Coconut source)
    return _coconut_tail_call_of(fold(s, _F.list).__fmap__)(linesToText)  #176 (line in Coconut source)


# The environment:


#: arguments :: MonadIO io => io [Text]
if not TYPE_CHECKING: _coconut_lazy_annotate_def(strict)  #174 (line in Coconut source)


arguments: IO[_coconut.typing.Sequence[str]] = _any_monad(_E.getArgs)  #183 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #183 (line in Coconut source)


@_coconut_tco  #186 (line in Coconut source)
def export(name: str, value: str) -> IO[Unit]:  #186 (line in Coconut source)
    """export :: MonadIO io => Text -> Text -> io ()"""  #187 (line in Coconut source)
    return _coconut_tail_call_of(_any_monad)(_E.setEnv(name, value))  #188 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(export)  #186 (line in Coconut source)


@_coconut_tco  #191 (line in Coconut source)
def unset(name: str) -> IO[Unit]:  #191 (line in Coconut source)
    """unset :: MonadIO io => Text -> io ()"""  #192 (line in Coconut source)
    return _coconut_tail_call_of(_any_monad)(_E.unsetEnv(name))  #193 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unset)  #191 (line in Coconut source)


@_coconut_tco  #196 (line in Coconut source)
def need(name: str) -> IO[Maybe[str]]:  #196 (line in Coconut source)
    """need :: MonadIO io => Text -> io (Maybe Text)"""  #197 (line in Coconut source)
    return _coconut_tail_call_of(_any_monad)(_E.lookupEnv(name))  #198 (line in Coconut source)


#: env :: MonadIO io => io [(Text, Text)]
if not TYPE_CHECKING: _coconut_lazy_annotate_def(need)  #196 (line in Coconut source)


env: IO[T.List[(_coconut.typing.Tuple[str, str])]] = _any_monad(_E.getEnvironment)  #202 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #202 (line in Coconut source)

#: hostname :: MonadIO io => io Text
hostname: IO[str] = _io(_socket.gethostname)  #205 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #205 (line in Coconut source)


# Directories:


@_coconut_tco  #211 (line in Coconut source)
def cd(path: str) -> IO[Unit]:  #211 (line in Coconut source)
    """cd :: MonadIO io => FilePath -> io ()"""  #212 (line in Coconut source)
    return _coconut_tail_call_of(_any_monad)(_D.setCurrentDirectory(path))  #213 (line in Coconut source)


#: pwd :: MonadIO io => io FilePath
if not TYPE_CHECKING: _coconut_lazy_annotate_def(cd)  #211 (line in Coconut source)


pwd: IO[str] = _any_monad(_D.getCurrentDirectory)  #217 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #217 (line in Coconut source)

#: home :: MonadIO io => io FilePath
home: IO[str] = _any_monad(_D.getHomeDirectory)  #220 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #220 (line in Coconut source)


@_coconut_tco  #223 (line in Coconut source)
def pushd(path: str) -> Managed[Unit]:  #223 (line in Coconut source)
    """pushd :: MonadManaged managed => FilePath -> managed () -- cd, for the rest of the block"""  #224 (line in Coconut source)
    return _coconut_tail_call_of(using)(  #225 (line in Coconut source)
        managed_(  #226 (line in Coconut source)
            lambda rest: asIO(pwd).__bind__(  #227 (line in Coconut source)
                lambda here: bracket(asIO(cd(path)), lambda _: asIO(cd(here)), lambda _: rest))))  #228 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pushd)  #223 (line in Coconut source)


@_coconut_tco  #234 (line in Coconut source)
def readlink(path: str) -> IO[str]:  #234 (line in Coconut source)
    """readlink :: MonadIO io => FilePath -> io FilePath"""  #235 (line in Coconut source)
    return _coconut_tail_call_of(_any_monad)(_D.getSymbolicLinkTarget(path))  #236 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readlink)  #234 (line in Coconut source)


@_coconut_tco  #239 (line in Coconut source)
def realpath(path: str) -> IO[str]:  #239 (line in Coconut source)
    """realpath :: MonadIO io => FilePath -> io FilePath"""  #240 (line in Coconut source)
    return _coconut_tail_call_of(_any_monad)(_D.canonicalizePath(path))  #241 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(realpath)  #239 (line in Coconut source)


def _children(path: str) -> T.List[str]:  #244 (line in Coconut source)
    if _os.access(path, _os.R_OK):  #245 (line in Coconut source)
        return [combine(path, name) for name in _os.listdir(path)]  #246 (line in Coconut source)
    # (it's an error if there's nothing there)
    _os.stat(path)  #248 (line in Coconut source)
    return []  #249 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_children)  #244 (line in Coconut source)


@_coconut_tco  #252 (line in Coconut source)
def ls(path: str) -> Shell[str]:  #252 (line in Coconut source)
    """ls :: FilePath -> Shell FilePath -- everything in a directory, except . and .."""  #253 (line in Coconut source)
    return _coconut_tail_call_of(Shell)(lambda step: all(map(step, _children(path))))  #254 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ls)  #252 (line in Coconut source)


def _descending(path: str, enter: _coconut.typing.Callable[[int, str], bool], depth: int=1) -> _coconut.typing.Iterable[(_coconut.typing.Tuple[int, str])]:  #257 (line in Coconut source)
    """What's in a directory, each before what's in it, with how deep it is."""  #258 (line in Coconut source)
    return (  #259 (line in Coconut source)
        found  #260 (line in Coconut source)
        for child in _children(path)  #261 (line in Coconut source)
        for found in _coconut_flatten(_coconut.next(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: ((depth, child),), lambda: (  #262 (line in Coconut source)
            _descending(child, enter, depth + 1)  #263 (line in Coconut source)
            if _os.path.isdir(child) and enter(depth, child)  #264 (line in Coconut source)
            else ()))) for child in (child,))))  #265 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_descending)  #257 (line in Coconut source)


@_coconut_tco  #270 (line in Coconut source)
def lstree(path: str) -> Shell[str]:  #270 (line in Coconut source)
    """lstree :: FilePath -> Shell FilePath -- everything under a directory"""  #271 (line in Coconut source)
    return _coconut_tail_call_of(lsif)(lambda _: IO.__pure__(True), path)  #272 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lstree)  #270 (line in Coconut source)


@_coconut_tco  #275 (line in Coconut source)
def lsif(pred: _coconut.typing.Callable[[str], IO[bool]], path: str) -> Shell[str]:  #275 (line in Coconut source)
    """lsif :: (FilePath -> IO Bool) -> FilePath -> Shell FilePath -- entering only some directories"""  #276 (line in Coconut source)
    return _coconut_tail_call_of(Shell)(  #277 (line in Coconut source)
        lambda step: all(  #278 (line in Coconut source)
            map(  #279 (line in Coconut source)
                step,  #280 (line in Coconut source)
                (child for _, child in _descending(path, lambda _, dir_: unIO(pred(dir_)))))))  #281 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lsif)  #275 (line in Coconut source)


@_coconut_tco  #287 (line in Coconut source)
def lsdepth(least: int, most: int, path: str) -> Shell[str]:  #287 (line in Coconut source)
    """lsdepth :: Int -> Int -> FilePath -> Shell FilePath -- what's this deep (1 is in the directory itself)"""  #288 (line in Coconut source)
    return _coconut_tail_call_of(Shell)(lambda step: all(map(step, (  #289 (line in Coconut source)
        child  #290 (line in Coconut source)
        for depth, child in _descending(path, lambda depth, _: depth < most)  #291 (line in Coconut source)
        if least <= depth <= most))))  #292 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lsdepth)  #287 (line in Coconut source)


@_coconut_tco  #296 (line in Coconut source)
def find(p: AsPattern[T.Any], path: str) -> Shell[str]:  #296 (line in Coconut source)
    """find :: Pattern a -> FilePath -> Shell FilePath -- everything under it that matches, without following links"""  #297 (line in Coconut source)
    return _coconut_tail_call_of(findtree)(p, lsif(isNotSymbolicLink, path))  #298 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(find)  #296 (line in Coconut source)


@_coconut_tco  #301 (line in Coconut source)
def findtree(p: AsPattern[T.Any], paths: Shell[str]) -> Shell[str]:  #301 (line in Coconut source)
    """findtree :: Pattern a -> Shell FilePath -> Shell FilePath"""  #302 (line in Coconut source)
    return _coconut_tail_call_of(_filtered)(_coconut_partial(_matches, p), paths)  #303 (line in Coconut source)


# Files:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findtree)  #301 (line in Coconut source)


def _move(source: str, target: str) -> (_coconut.typing.Tuple[()]):  #309 (line in Coconut source)
    try:  #310 (line in Coconut source)
        _os.replace(source, target)  #311 (line in Coconut source)
    except OSError as err_:  #312 (line in Coconut source)
        # (it can't be moved to another file system)
        if err_.errno != _errno.EXDEV:  #314 (line in Coconut source)
            raise  #315 (line in Coconut source)
        _shutil.copy(source, target)  #316 (line in Coconut source)
        _os.remove(source)  #317 (line in Coconut source)
    return ()  #318 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_move)  #309 (line in Coconut source)


@_coconut_tco  #321 (line in Coconut source)
def mv(source: str, target: str) -> IO[Unit]:  #321 (line in Coconut source)
    """mv :: MonadIO io => FilePath -> FilePath -> io ()"""  #322 (line in Coconut source)
    return _coconut_tail_call_of(_io)(lambda: _move(source, target))  #323 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mv)  #321 (line in Coconut source)


@_coconut_tco  #326 (line in Coconut source)
def mkdir(path: str) -> IO[Unit]:  #326 (line in Coconut source)
    """mkdir :: MonadIO io => FilePath -> io ()"""  #327 (line in Coconut source)
    return _coconut_tail_call_of(_any_monad)(_D.createDirectory(path))  #328 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkdir)  #326 (line in Coconut source)


@_coconut_tco  #331 (line in Coconut source)
def mktree(path: str) -> IO[Unit]:  #331 (line in Coconut source)
    """mktree :: MonadIO io => FilePath -> io () -- with the directories that it's in"""  #332 (line in Coconut source)
    return _coconut_tail_call_of(_any_monad)(_D.createDirectoryIfMissing(True, path))  #333 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mktree)  #331 (line in Coconut source)


@_coconut_tco  #336 (line in Coconut source)
def cp(source: str, target: str) -> IO[Unit]:  #336 (line in Coconut source)
    """cp :: MonadIO io => FilePath -> FilePath -> io ()"""  #337 (line in Coconut source)
    return _coconut_tail_call_of(_any_monad)(_D.copyFile(source, target))  #338 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cp)  #336 (line in Coconut source)


@_coconut_tco  #341 (line in Coconut source)
def symlink(target: str, link: str) -> IO[Unit]:  #341 (line in Coconut source)
    """symlink :: MonadIO io => FilePath -> FilePath -> io ()"""  #342 (line in Coconut source)
    return _coconut_tail_call_of(_unit)(lambda: _os.symlink(target, link))  #343 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(symlink)  #341 (line in Coconut source)


@_coconut_tco  #346 (line in Coconut source)
def isNotSymbolicLink(path: str) -> IO[bool]:  #346 (line in Coconut source)
    """isNotSymbolicLink :: MonadIO io => FilePath -> io Bool"""  #347 (line in Coconut source)
    return _coconut_tail_call_of(_io)(lambda: not isSymbolicLink(_os.lstat(path)))  #348 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isNotSymbolicLink)  #346 (line in Coconut source)


@_coconut_tco  #351 (line in Coconut source)
def _copy_all(  #351 (line in Coconut source)
    found: Shell[str],  #352 (line in Coconut source)
    source: str,  #353 (line in Coconut source)
    target: str,  #354 (line in Coconut source)
    copy: _coconut.typing.Callable[[str, str], object]  #355 (line in Coconut source)
    ) -> IO[Unit]:  #356 (line in Coconut source)
    """Copies what's found under one directory to the same places in another."""  #357 (line in Coconut source)

    def each(old: str) -> (_coconut.typing.Tuple[()]):  #359 (line in Coconut source)
        rest = _strip_prefix(dropTrailingPathSeparator(source) + "/", old)  #360 (line in Coconut source)
        if (isinstance)(rest, Just):  #361 (line in Coconut source)
            new = combine(target, rest.x)  #362 (line in Coconut source)
            is_dir = _os.path.isdir(old) and not (  #363 (line in Coconut source)
                copy is _copy_or_link and _os.path.islink(old))  #364 (line in Coconut source)
            _os.makedirs(new if is_dir else takeDirectory(new), exist_ok=True)  #366 (line in Coconut source)
            if not is_dir:  #367 (line in Coconut source)
                copy(old, new)  #368 (line in Coconut source)
        return ()  #369 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(each, None, lambda: {"str": lambda: str, "_coconut": lambda: _coconut})  #359 (line in Coconut source)


    return _coconut_tail_call_of(sh)(found.__fmap__(each))  #371 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_copy_all)  #351 (line in Coconut source)


@_coconut_tco  #374 (line in Coconut source)
def _copy_or_link(old: str, new: str) -> object:  #374 (line in Coconut source)
    if _os.path.islink(old):  #377 (line in Coconut source)
        return _coconut_tail_call_of(_os.symlink)(_os.readlink(old), new)  #376 (line in Coconut source)
    return _coconut_tail_call_of(_shutil.copy)(old, new)  #378 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_copy_or_link)  #374 (line in Coconut source)


@_coconut_tco  #382 (line in Coconut source)
def cptree(source: str, target: str) -> IO[Unit]:  #382 (line in Coconut source)
    """cptree :: MonadIO io => FilePath -> FilePath -> io () -- all of a directory, whose links stay links"""  #383 (line in Coconut source)
    return _coconut_tail_call_of(_copy_all)(lsif(isNotSymbolicLink, source), source, target, _copy_or_link)  #384 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cptree)  #382 (line in Coconut source)


@_coconut_tco  #387 (line in Coconut source)
def cptreeL(source: str, target: str) -> IO[Unit]:  #387 (line in Coconut source)
    """cptreeL :: MonadIO io => FilePath -> FilePath -> io () -- all of a directory, copying what links are to"""  #388 (line in Coconut source)
    return _coconut_tail_call_of(_copy_all)(lstree(source), source, target, _shutil.copy)  #389 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cptreeL)  #387 (line in Coconut source)


@_coconut_tco  #392 (line in Coconut source)
def rm(path: str) -> IO[Unit]:  #392 (line in Coconut source)
    """rm :: MonadIO io => FilePath -> io ()"""  #393 (line in Coconut source)
    return _coconut_tail_call_of(_any_monad)(_D.removeFile(path))  #394 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rm)  #392 (line in Coconut source)


@_coconut_tco  #397 (line in Coconut source)
def rmdir(path: str) -> IO[Unit]:  #397 (line in Coconut source)
    """rmdir :: MonadIO io => FilePath -> io () -- an empty directory"""  #398 (line in Coconut source)
    return _coconut_tail_call_of(_any_monad)(_D.removeDirectory(path))  #399 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rmdir)  #397 (line in Coconut source)


@_coconut_tco  #402 (line in Coconut source)
def rmtree(path: str) -> IO[Unit]:  #402 (line in Coconut source)
    """rmtree :: MonadIO io => FilePath -> io () -- and everything in it (but not what's linked to)"""  #403 (line in Coconut source)
    return _coconut_tail_call_of(_unit)(  #404 (line in Coconut source)
        lambda: _shutil.rmtree(path) if isDirectory(_os.lstat(path)) else _os.remove(path))  #405 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rmtree)  #402 (line in Coconut source)


@_coconut_tco  #409 (line in Coconut source)
def testfile(path: str) -> IO[bool]:  #409 (line in Coconut source)
    """testfile :: MonadIO io => FilePath -> io Bool"""  #410 (line in Coconut source)
    return _coconut_tail_call_of(_any_monad)(_D.doesFileExist(path))  #411 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(testfile)  #409 (line in Coconut source)


@_coconut_tco  #414 (line in Coconut source)
def testdir(path: str) -> IO[bool]:  #414 (line in Coconut source)
    """testdir :: MonadIO io => FilePath -> io Bool"""  #415 (line in Coconut source)
    return _coconut_tail_call_of(_any_monad)(_D.doesDirectoryExist(path))  #416 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(testdir)  #414 (line in Coconut source)


@_coconut_tco  #419 (line in Coconut source)
def testpath(path: str) -> IO[bool]:  #419 (line in Coconut source)
    """testpath :: MonadIO io => FilePath -> io Bool -- whether there's either there"""  #420 (line in Coconut source)
    return _coconut_tail_call_of(_io)(lambda: _os.path.exists(path))  #421 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(testpath)  #419 (line in Coconut source)


@_coconut_tco  #424 (line in Coconut source)
def touch(path: str) -> IO[Unit]:  #424 (line in Coconut source)
    """touch :: MonadIO io => FilePath -> io ()"""  #425 (line in Coconut source)
    return _coconut_tail_call_of(_unit)(lambda: _os.utime(path) if _os.path.isfile(path) else open(path, "w").close())  #426 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(touch)  #424 (line in Coconut source)


@_coconut_tco  #429 (line in Coconut source)
def _opened(mode: IOMode, path: str) -> Managed[_IO.Handle]:  #429 (line in Coconut source)
    return _coconut_tail_call_of(using)(  #429 (line in Coconut source)
        managed(lambda use: withFile(path, mode, use)))  #430 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_opened)  #429 (line in Coconut source)


@_coconut_tco  #434 (line in Coconut source)
def readonly(path: str) -> Managed[_IO.Handle]:  #434 (line in Coconut source)
    """readonly :: MonadManaged managed => FilePath -> managed Handle"""  #435 (line in Coconut source)
    return _coconut_tail_call_of(_opened)(ReadMode(), path)  #436 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readonly)  #434 (line in Coconut source)


@_coconut_tco  #439 (line in Coconut source)
def writeonly(path: str) -> Managed[_IO.Handle]:  #439 (line in Coconut source)
    """writeonly :: MonadManaged managed => FilePath -> managed Handle"""  #440 (line in Coconut source)
    return _coconut_tail_call_of(_opened)(WriteMode(), path)  #441 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeonly)  #439 (line in Coconut source)


@_coconut_tco  #444 (line in Coconut source)
def appendonly(path: str) -> Managed[_IO.Handle]:  #444 (line in Coconut source)
    """appendonly :: MonadManaged managed => FilePath -> managed Handle"""  #445 (line in Coconut source)
    return _coconut_tail_call_of(_opened)(AppendMode(), path)  #446 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(appendonly)  #444 (line in Coconut source)


@_coconut_tco  #449 (line in Coconut source)
def mktempdir(directory: str, prefix: str) -> Managed[str]:  #449 (line in Coconut source)
    """mktempdir :: MonadManaged managed => FilePath -> Text -> managed FilePath -- removed after the block"""  #450 (line in Coconut source)
    return _coconut_tail_call_of(using)(managed(lambda use: _Temp.withTempDirectory(directory, prefix, use)))  #451 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mktempdir)  #449 (line in Coconut source)


@_coconut_tco  #454 (line in Coconut source)
def mktemp(directory: str, prefix: str) -> Managed[(_coconut.typing.Tuple[str, _IO.Handle])]:  #454 (line in Coconut source)
    """mktemp :: MonadManaged managed => FilePath -> Text -> managed (FilePath, Handle)"""  #455 (line in Coconut source)
    return _coconut_tail_call_of(using)(  #456 (line in Coconut source)
        managed(  #457 (line in Coconut source)
            lambda use: _Temp.withTempFile(  #458 (line in Coconut source)
                directory, prefix, lambda path, handle: use((path, handle)))))  #459 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mktemp)  #454 (line in Coconut source)


@_coconut_tco  #465 (line in Coconut source)
def mktempfile(directory: str, prefix: str) -> Managed[str]:  #465 (line in Coconut source)
    """mktempfile :: MonadManaged managed => FilePath -> Text -> managed FilePath"""  #466 (line in Coconut source)
    return _coconut_tail_call_of(using)(  #467 (line in Coconut source)
        managed(  #468 (line in Coconut source)
            lambda use: _Temp.withTempFile(  #469 (line in Coconut source)
                directory,  #470 (line in Coconut source)
                prefix,  #471 (line in Coconut source)
                lambda path, handle: (IO.__bind__)(hClose(handle), (lambda _: use(path))))))  #472 (line in Coconut source)


# Permissions:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mktempfile)  #465 (line in Coconut source)


@deriving(Ord, Read)  #481 (line in Coconut source)
class Permissions(_coconut.NamedTuple("Permissions", [("can_read", 'bool'), ("can_write", 'bool'), ("can_execute", 'bool')])):  #482 (line in Coconut source)
    """
    data Permissions = Permissions {_readable, _writable, _executable :: Bool}
    -- the owner's permissions, where a directory that's executable can be entered
    """  #490 (line in Coconut source)


    __slots__ = ()  #482 (line in Coconut source)
    _coconut_is_data = True  #482 (line in Coconut source)
    __match_args__ = ('can_read', 'can_write', 'can_execute')  #482 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #482 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #482 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #482 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #482 (line in Coconut source)
    def __eq__(self, other):  #482 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #482 (line in Coconut source)
    def __hash__(self):  #482 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #482 (line in Coconut source)
    if not TYPE_CHECKING:  #482 (line in Coconut source)
        can_read: bool  #482 (line in Coconut source)
        can_write: bool  #482 (line in Coconut source)
        can_execute: bool  #482 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #482 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #482 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #482 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #482 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #482 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (can_read, can_write, can_execute,) = _coconut.data_field_getters(3)  #482 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #482 (line in Coconut source)
    def __new__(cls,  #482 (line in Coconut source)
        can_read: bool=False,  #483 (line in Coconut source)
        can_write: bool=False,  #484 (line in Coconut source)
        can_execute: bool=False):  #485 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (can_read, can_write, can_execute))  #482 (line in Coconut source)
    if not TYPE_CHECKING:  #482 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2]}  #482 (line in Coconut source)
        _field_defaults = {"can_read": __new__.__defaults__[0], "can_write": __new__.__defaults__[1], "can_execute": __new__.__defaults__[2]}  #482 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('can_read', 'can_write', 'can_execute'))  #482 (line in Coconut source)

@_coconut_tco  #493 (line in Coconut source)
def _from_system(p: _D.Permissions) -> Permissions:  #493 (line in Coconut source)
    return _coconut_tail_call_of(Permissions)(  #493 (line in Coconut source)
        _D.readable(p), _D.writable(p), _D.executable(p) or _D.searchable(p))  #494 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_system)  #493 (line in Coconut source)


@_coconut_tco  #498 (line in Coconut source)
def _to_system(p: Permissions) -> _D.Permissions:  #498 (line in Coconut source)
    return _coconut_tail_call_of((_D.setOwnerExecutable))(p.can_execute,  #502 (line in Coconut source)
        (_D.setOwnerWritable)(p.can_write,  #501 (line in Coconut source)
        (_D.setOwnerReadable)(p.can_read,  #500 (line in Coconut source)
        _D.emptyPermissions)))  #499 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_to_system)  #498 (line in Coconut source)


def _change_mode(change: _coconut.typing.Callable[[Permissions], Permissions], path: str) -> Permissions:  #506 (line in Coconut source)
    before = unIO(getmod(path))  #507 (line in Coconut source)
    after = change(before)  #508 (line in Coconut source)
    if after != before:  #509 (line in Coconut source)
        unIO(setmod(after, path))  #510 (line in Coconut source)
    return after  #511 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_change_mode)  #506 (line in Coconut source)


@_coconut_tco  #514 (line in Coconut source)
def chmod(change: _coconut.typing.Callable[[Permissions], Permissions], path: str) -> IO[Permissions]:  #514 (line in Coconut source)
    """chmod :: MonadIO io => (Permissions -> Permissions) -> FilePath -> io Permissions -- as in chmod(rwx, path)"""  #515 (line in Coconut source)
    return _coconut_tail_call_of(_io)(lambda: _change_mode(change, path))  #516 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(chmod)  #514 (line in Coconut source)


@_coconut_tco  #519 (line in Coconut source)
def getmod(path: str) -> IO[Permissions]:  #519 (line in Coconut source)
    """getmod :: MonadIO io => FilePath -> io Permissions"""  #520 (line in Coconut source)
    return _coconut_tail_call_of(_any_monad)(_D.getPermissions(path).__fmap__(_from_system))  #521 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getmod)  #519 (line in Coconut source)


@_coconut_tco  #524 (line in Coconut source)
def setmod(permissions: Permissions, path: str) -> IO[Unit]:  #524 (line in Coconut source)
    """setmod :: MonadIO io => Permissions -> FilePath -> io ()"""  #525 (line in Coconut source)
    return _coconut_tail_call_of(_any_monad)(_D.setPermissions(path, _to_system(permissions)))  #526 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setmod)  #524 (line in Coconut source)


@_coconut_tco  #529 (line in Coconut source)
def copymod(source: str, target: str) -> IO[Unit]:  #529 (line in Coconut source)
    """copymod :: MonadIO io => FilePath -> FilePath -> io ()"""  #530 (line in Coconut source)
    return _coconut_tail_call_of(_any_monad)(_D.copyPermissions(source, target))  #531 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(copymod)  #529 (line in Coconut source)


@_coconut_tco  #534 (line in Coconut source)
def readable(p: Permissions) -> Permissions:  #534 (line in Coconut source)
    return _coconut_tail_call_of(p._replace)(can_read=True)  #534 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readable)  #534 (line in Coconut source)


@_coconut_tco  #537 (line in Coconut source)
def nonreadable(p: Permissions) -> Permissions:  #537 (line in Coconut source)
    return _coconut_tail_call_of(p._replace)(can_read=False)  #537 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nonreadable)  #537 (line in Coconut source)


@_coconut_tco  #540 (line in Coconut source)
def writable(p: Permissions) -> Permissions:  #540 (line in Coconut source)
    return _coconut_tail_call_of(p._replace)(can_write=True)  #540 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writable)  #540 (line in Coconut source)


@_coconut_tco  #543 (line in Coconut source)
def nonwritable(p: Permissions) -> Permissions:  #543 (line in Coconut source)
    return _coconut_tail_call_of(p._replace)(can_write=False)  #543 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nonwritable)  #543 (line in Coconut source)


@_coconut_tco  #546 (line in Coconut source)
def executable(p: Permissions) -> Permissions:  #546 (line in Coconut source)
    return _coconut_tail_call_of(p._replace)(can_execute=True)  #546 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(executable)  #546 (line in Coconut source)


@_coconut_tco  #549 (line in Coconut source)
def nonexecutable(p: Permissions) -> Permissions:  #549 (line in Coconut source)
    return _coconut_tail_call_of(p._replace)(can_execute=False)  #549 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nonexecutable)  #549 (line in Coconut source)


def _exactly(read: bool, write: bool, execute: bool) -> (_coconut.typing.Callable[[Permissions], Permissions]):  #552 (line in Coconut source)
    return const(Permissions(read, write, execute))  #553 (line in Coconut source)


#: ooo :: Permissions -> Permissions -- nothing's allowed
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_exactly)  #552 (line in Coconut source)


ooo = _exactly(False, False, False)  #557 (line in Coconut source)
#: roo :: Permissions -> Permissions
roo = _exactly(True, False, False)  #559 (line in Coconut source)
#: owo :: Permissions -> Permissions
owo = _exactly(False, True, False)  #561 (line in Coconut source)
#: oox :: Permissions -> Permissions
oox = _exactly(False, False, True)  #563 (line in Coconut source)
#: rwo :: Permissions -> Permissions
rwo = _exactly(True, True, False)  #565 (line in Coconut source)
#: rox :: Permissions -> Permissions
rox = _exactly(True, False, True)  #567 (line in Coconut source)
#: owx :: Permissions -> Permissions
owx = _exactly(False, True, True)  #569 (line in Coconut source)
#: rwx :: Permissions -> Permissions
rwx = _exactly(True, True, True)  #571 (line in Coconut source)


# Times and sizes:


@_coconut_tco  #577 (line in Coconut source)
def _utc_now() -> _datetime.datetime:  #577 (line in Coconut source)
    return _coconut_tail_call_of(_datetime.datetime.now)(_datetime.timezone.utc)  #577 (line in Coconut source)


#: date :: MonadIO io => io UTCTime
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_utc_now)  #577 (line in Coconut source)


date: IO[_datetime.datetime] = _io(_utc_now)  #581 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #581 (line in Coconut source)


@_coconut_tco  #584 (line in Coconut source)
def datefile(path: str) -> IO[_datetime.datetime]:  #584 (line in Coconut source)
    """datefile :: MonadIO io => FilePath -> io UTCTime -- when it was last changed"""  #585 (line in Coconut source)
    return _coconut_tail_call_of(_any_monad)(_D.getModificationTime(path))  #586 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(datefile)  #584 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #589 (line in Coconut source)

@_coconut_tco  #590 (line in Coconut source)
def time(action: IO[_coconut_typevar_A_3]) -> IO[(_coconut.typing.Tuple[_coconut_typevar_A_3, NominalDiffTime])]:  #589 (line in Coconut source)
    """time :: MonadIO io => io a -> io (a, NominalDiffTime) -- what it gives, and how long it took"""  #590 (line in Coconut source)

    def timed() -> (_coconut.typing.Tuple[_coconut_typevar_A_3, NominalDiffTime]):  #592 (line in Coconut source)
        start = _time.monotonic_ns()  #593 (line in Coconut source)
        result = unIO(action)  #594 (line in Coconut source)
        return (  #595 (line in Coconut source)
            result,  #596 (line in Coconut source)
            secondsToNominalDiffTime(_Fraction(_time.monotonic_ns() - start, 10**9)))  #597 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(timed, None, lambda: {"_coconut": lambda: _coconut, "_coconut_typevar_A_3": lambda: _coconut_typevar_A_3, "NominalDiffTime": lambda: NominalDiffTime})  #592 (line in Coconut source)


    return _coconut_tail_call_of(_io)(timed)  #600 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(time)  #589 (line in Coconut source)


if TYPE_CHECKING:  #603 (line in Coconut source)
    def _microseconds(length: _coconut.typing.Union[NominalDiffTime, float]) -> int:  #603 (line in Coconut source)

        _coconut_case_instance_0 = _coconut.instance_of(NominalDiffTime, _coconut.typing.cast(NominalDiffTime, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #605 (line in Coconut source)
        if _coconut.is_instance(length, _coconut_case_instance_0):  #605 (line in Coconut source)
            _coconut_case_length_0 = length  #605 (line in Coconut source)
            return int(_coconut_case_length_0.seconds() * 10**6)  #605 (line in Coconut source)
        return int(length * 10**6)  #606 (line in Coconut source)


else:  #603 (line in Coconut source)
    @_coconut_match_params('0 length', {"length": '_coconut.typing.Union[NominalDiffTime, float]', "return": 'int'})  #603 (line in Coconut source)
    def _microseconds(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #603 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #603 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #603 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #603 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #603 (line in Coconut source)
        if not _coconut_match_check_0:  #605 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #605 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("length" in _coconut_match_kwargs)):  #605 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("length")  #605 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_0, NominalDiffTime):  #605 (line in Coconut source)
                    _coconut_match_set_name_length = _coconut_match_temp_0  #605 (line in Coconut source)
                    if not _coconut_match_kwargs:  #605 (line in Coconut source)
                        _coconut_match_check_0 = True  #605 (line in Coconut source)
            if _coconut_match_check_0:  #605 (line in Coconut source)
                length = _coconut_match_set_name_length  #605 (line in Coconut source)

                return int(length.seconds() * 10**6)  #605 (line in Coconut source)

        if not _coconut_match_check_0:  #606 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #606 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("length" in _coconut_match_kwargs)):  #606 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("length")  #606 (line in Coconut source)
                _coconut_match_set_name_length = _coconut_match_temp_1  #606 (line in Coconut source)
                if not _coconut_match_kwargs:  #606 (line in Coconut source)
                    _coconut_match_check_0 = True  #606 (line in Coconut source)
            if _coconut_match_check_0:  #606 (line in Coconut source)
                length = _coconut_match_set_name_length  #606 (line in Coconut source)

                return int(length * 10**6)  #606 (line in Coconut source)



        if _coconut_match_check_0 is False:  #603 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _microseconds', _coconut_match_args, _coconut_match_kwargs)  #603 (line in Coconut source)




@_coconut_tco  #609 (line in Coconut source)
def sleep(length: _coconut.typing.Union[NominalDiffTime, float]) -> IO[Unit]:  #609 (line in Coconut source)
    """sleep :: MonadIO io => NominalDiffTime -> io () -- a number is of seconds"""  #610 (line in Coconut source)
    return _coconut_tail_call_of(_any_monad)(_threadDelay(_microseconds(length)))  #611 (line in Coconut source)


#: data FileStatus -- what stat gives, whose fields are Python's
if not TYPE_CHECKING: _coconut_lazy_annotate_def(sleep)  #609 (line in Coconut source)


if TYPE_CHECKING:  #615 (line in Coconut source)
    FileStatus = _coconut.TypeAliasType("FileStatus", '_os.stat_result')  # type: _coconut.typing.TypeAlias  #615 (line in Coconut source)
else:  #615 (line in Coconut source)
    FileStatus = _coconut_type_alias('FileStatus', '_os.stat_result', _coconut.globals())  #615 (line in Coconut source)



@_coconut_tco  #618 (line in Coconut source)
def stat(path: str) -> IO[FileStatus]:  #618 (line in Coconut source)
    """stat :: MonadIO io => FilePath -> io FileStatus"""  #619 (line in Coconut source)
    return _coconut_tail_call_of(_io)(lambda: _os.stat(path))  #620 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stat)  #618 (line in Coconut source)


@_coconut_tco  #623 (line in Coconut source)
def lstat(path: str) -> IO[FileStatus]:  #623 (line in Coconut source)
    """lstat :: MonadIO io => FilePath -> io FileStatus -- of a link itself"""  #624 (line in Coconut source)
    return _coconut_tail_call_of(_io)(lambda: _os.lstat(path))  #625 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lstat)  #623 (line in Coconut source)


@_coconut_tco  #628 (line in Coconut source)
def fileSize(status: FileStatus) -> Size:  #628 (line in Coconut source)
    """fileSize :: FileStatus -> Size"""  #629 (line in Coconut source)
    return _coconut_tail_call_of(Size)(status.st_size)  #630 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fileSize)  #628 (line in Coconut source)


@_coconut_tco  #633 (line in Coconut source)
def _posix_time(ns: int) -> NominalDiffTime:  #633 (line in Coconut source)
    return _coconut_tail_call_of(secondsToNominalDiffTime)(  #633 (line in Coconut source)
        _Fraction(ns, 10**9))  #634 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_posix_time)  #633 (line in Coconut source)


@_coconut_tco  #638 (line in Coconut source)
def accessTime(status: FileStatus) -> NominalDiffTime:  #638 (line in Coconut source)
    """accessTime :: FileStatus -> POSIXTime"""  #639 (line in Coconut source)
    return _coconut_tail_call_of(_posix_time)(status.st_atime_ns)  #640 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(accessTime)  #638 (line in Coconut source)


@_coconut_tco  #643 (line in Coconut source)
def modificationTime(status: FileStatus) -> NominalDiffTime:  #643 (line in Coconut source)
    """modificationTime :: FileStatus -> POSIXTime"""  #644 (line in Coconut source)
    return _coconut_tail_call_of(_posix_time)(status.st_mtime_ns)  #645 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modificationTime)  #643 (line in Coconut source)


@_coconut_tco  #648 (line in Coconut source)
def statusChangeTime(status: FileStatus) -> NominalDiffTime:  #648 (line in Coconut source)
    """statusChangeTime :: FileStatus -> POSIXTime"""  #649 (line in Coconut source)
    return _coconut_tail_call_of(_posix_time)(status.st_ctime_ns)  #650 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(statusChangeTime)  #648 (line in Coconut source)


def _is_kind(test: _coconut.typing.Callable[[int], bool]) -> (_coconut.typing.Callable[[FileStatus], bool]):  #653 (line in Coconut source)
    return lambda status: test(status.st_mode)  #653 (line in Coconut source)


#: isBlockDevice :: FileStatus -> Bool
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_kind)  #653 (line in Coconut source)


isBlockDevice = _is_kind(_stat.S_ISBLK)  #657 (line in Coconut source)
#: isCharacterDevice :: FileStatus -> Bool
isCharacterDevice = _is_kind(_stat.S_ISCHR)  #659 (line in Coconut source)
#: isNamedPipe :: FileStatus -> Bool
isNamedPipe = _is_kind(_stat.S_ISFIFO)  #661 (line in Coconut source)
#: isRegularFile :: FileStatus -> Bool
isRegularFile = _is_kind(_stat.S_ISREG)  #663 (line in Coconut source)
#: isDirectory :: FileStatus -> Bool
isDirectory = _is_kind(_stat.S_ISDIR)  #665 (line in Coconut source)
#: isSymbolicLink :: FileStatus -> Bool
isSymbolicLink = _is_kind(_stat.S_ISLNK)  #667 (line in Coconut source)
#: isSocket :: FileStatus -> Bool
isSocket = _is_kind(_stat.S_ISSOCK)  #669 (line in Coconut source)


@_coconut_tco  #672 (line in Coconut source)
def _changed_at(path: str) -> _datetime.datetime:  #672 (line in Coconut source)
    return _coconut_tail_call_of(_datetime.datetime.fromtimestamp)(_os.lstat(path).st_mtime, _datetime.timezone.utc)  #673 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_changed_at)  #672 (line in Coconut source)


@_coconut_tco  #676 (line in Coconut source)
def cmin(t: _datetime.datetime, path: str) -> IO[bool]:  #676 (line in Coconut source)
    """cmin :: MonadIO io => UTCTime -> FilePath -> io Bool -- whether it's changed after then"""  #677 (line in Coconut source)
    return _coconut_tail_call_of(_io)(lambda: _changed_at(path) > t)  #678 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cmin)  #676 (line in Coconut source)


@_coconut_tco  #681 (line in Coconut source)
def cmax(t: _datetime.datetime, path: str) -> IO[bool]:  #681 (line in Coconut source)
    """cmax :: MonadIO io => UTCTime -> FilePath -> io Bool -- whether it's changed before then"""  #682 (line in Coconut source)
    return _coconut_tail_call_of(_io)(lambda: _changed_at(path) < t)  #683 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cmax)  #681 (line in Coconut source)


if TYPE_CHECKING:  #687 (line in Coconut source)
    class _coconut_data_fields_Size(_coconut.data_ops, _coconut.NamedTuple("Size", [("count", 'int')])):  #687 (line in Coconut source)
        pass  #687 (line in Coconut source)
else:  #687 (line in Coconut source)
    _coconut_data_fields_Size = _coconut.NamedTuple("Size", [("count", 'int')])  #687 (line in Coconut source)
@deriving(Ord)  #686 (line in Coconut source)
class Size(_coconut_data_fields_Size):  #687 (line in Coconut source)
    """
    newtype Size = Size {_bytes :: Integer}
    -- of some data, made with B, KB, MiB, and so on, and shown by sz
    """  #691 (line in Coconut source)
    __slots__ = ()  #687 (line in Coconut source)
    _coconut_is_data = True  #687 (line in Coconut source)
    __match_args__ = ('count',)  #687 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #687 (line in Coconut source)
    def __eq__(self, other):  #687 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #687 (line in Coconut source)
    def __hash__(self):  #687 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #687 (line in Coconut source)
    if not TYPE_CHECKING:  #687 (line in Coconut source)
        count: int  #687 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #687 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #687 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #687 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #687 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #687 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (count,) = _coconut.data_field_getters(1)  #687 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #687 (line in Coconut source)

    def __show__(self) -> str:  #692 (line in Coconut source)
        return str(self.count)  #692 (line in Coconut source)


    @_coconut_tco  # type: ignore[override]  #694 (line in Coconut source)
    def __add__(self, other: Size) -> Size:  # type: ignore[override]  #694 (line in Coconut source)
        return _coconut_tail_call_of(Size)(self.count + other.count)  # type: ignore[override]  #694 (line in Coconut source)


    @_coconut_tco  #696 (line in Coconut source)
    def __sub__(self, other: Size) -> Size:  #696 (line in Coconut source)
        return _coconut_tail_call_of(Size)(self.count - other.count)  #696 (line in Coconut source)


    @_coconut_tco  # type: ignore[override]  #698 (line in Coconut source)
    def __mul__(self, n: int) -> Size:  # type: ignore[override]  #698 (line in Coconut source)
        return _coconut_tail_call_of(Size)(self.count * n)  # type: ignore[override]  #698 (line in Coconut source)


    __rmul__ = __mul__  # type: ignore  #700 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('count',))  # type: ignore  #700 (line in Coconut source)

@_coconut_tco  #703 (line in Coconut source)
def B(n: int) -> Size:  #703 (line in Coconut source)
    return _coconut_tail_call_of(Size)(n)  #703 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(B)  #703 (line in Coconut source)


@_coconut_tco  #706 (line in Coconut source)
def KB(n: int) -> Size:  #706 (line in Coconut source)
    return _coconut_tail_call_of(Size)(n * 1000)  #706 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(KB)  #706 (line in Coconut source)


@_coconut_tco  #709 (line in Coconut source)
def MB(n: int) -> Size:  #709 (line in Coconut source)
    return _coconut_tail_call_of(Size)(n * 1000**2)  #709 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(MB)  #709 (line in Coconut source)


@_coconut_tco  #712 (line in Coconut source)
def GB(n: int) -> Size:  #712 (line in Coconut source)
    return _coconut_tail_call_of(Size)(n * 1000**3)  #712 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(GB)  #712 (line in Coconut source)


@_coconut_tco  #715 (line in Coconut source)
def TB(n: int) -> Size:  #715 (line in Coconut source)
    return _coconut_tail_call_of(Size)(n * 1000**4)  #715 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(TB)  #715 (line in Coconut source)


@_coconut_tco  #718 (line in Coconut source)
def KiB(n: int) -> Size:  #718 (line in Coconut source)
    return _coconut_tail_call_of(Size)(n * 1024)  #718 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(KiB)  #718 (line in Coconut source)


@_coconut_tco  #721 (line in Coconut source)
def MiB(n: int) -> Size:  #721 (line in Coconut source)
    return _coconut_tail_call_of(Size)(n * 1024**2)  #721 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(MiB)  #721 (line in Coconut source)


@_coconut_tco  #724 (line in Coconut source)
def GiB(n: int) -> Size:  #724 (line in Coconut source)
    return _coconut_tail_call_of(Size)(n * 1024**3)  #724 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(GiB)  #724 (line in Coconut source)


@_coconut_tco  #727 (line in Coconut source)
def TiB(n: int) -> Size:  #727 (line in Coconut source)
    return _coconut_tail_call_of(Size)(n * 1024**4)  #727 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(TiB)  #727 (line in Coconut source)


def bytes(size: Size) -> int:  #730 (line in Coconut source)
    """bytes :: Integral n => Size -> n"""  #731 (line in Coconut source)
    return size.count  #732 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bytes)  #730 (line in Coconut source)


def kilobytes(size: Size) -> int:  #735 (line in Coconut source)
    """kilobytes :: Integral n => Size -> n -- rounded down, like the others"""  #736 (line in Coconut source)
    return size.count // 1000  #737 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(kilobytes)  #735 (line in Coconut source)


def megabytes(size: Size) -> int:  #740 (line in Coconut source)
    return size.count // 1000**2  #740 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(megabytes)  #740 (line in Coconut source)


def gigabytes(size: Size) -> int:  #743 (line in Coconut source)
    return size.count // 1000**3  #743 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gigabytes)  #743 (line in Coconut source)


def terabytes(size: Size) -> int:  #746 (line in Coconut source)
    return size.count // 1000**4  #746 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(terabytes)  #746 (line in Coconut source)


def kibibytes(size: Size) -> int:  #749 (line in Coconut source)
    return size.count // 1024  #749 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(kibibytes)  #749 (line in Coconut source)


def mebibytes(size: Size) -> int:  #752 (line in Coconut source)
    return size.count // 1024**2  #752 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mebibytes)  #752 (line in Coconut source)


def gibibytes(size: Size) -> int:  #755 (line in Coconut source)
    return size.count // 1024**3  #755 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gibibytes)  #755 (line in Coconut source)


def tebibytes(size: Size) -> int:  #758 (line in Coconut source)
    return size.count // 1024**4  #758 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tebibytes)  #758 (line in Coconut source)


def _show_size(size: Size) -> str:  #761 (line in Coconut source)
    # (turtle doesn't pad what's after the dot, so 1030 bytes are 1.30 KB there)
    power = next((k for k in (4, 3, 2, 1) if size.count >= 1000**k), 0)  #763 (line in Coconut source)
    whole, rest = divmod(size.count // 1000**max(power - 1, 0), 1000)  #764 (line in Coconut source)
    return f"{whole}.{rest:03} {'BKMGT'[power]}B" if power else f"{size.count} B"  #765 (line in Coconut source)


#: sz :: Format r (Size -> r) -- like 2.387 MB
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_show_size)  #761 (line in Coconut source)


sz: Format = makeFormat(_show_size)  #769 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #769 (line in Coconut source)


@_coconut_tco  #772 (line in Coconut source)
def _disk_usage(path: str) -> int:  #772 (line in Coconut source)
    if _os.path.isdir(path):  #777 (line in Coconut source)
        return sum(  #773 (line in Coconut source)
            (_os.path.getsize(child)  #774 (line in Coconut source)
            for _, child in _descending(path, lambda _, _dir: True)  #775 (line in Coconut source)
            if _os.path.isfile(child)))  #776 (line in Coconut source)
    return _coconut_tail_call_of(_os.path.getsize)(path)  #777 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_disk_usage)  #772 (line in Coconut source)


@_coconut_tco  #780 (line in Coconut source)
def du(path: str) -> IO[Size]:  #780 (line in Coconut source)
    """du :: MonadIO io => FilePath -> io Size -- of a file, or of all of the files under a directory"""  #781 (line in Coconut source)
    return _coconut_tail_call_of(_io)(lambda: Size(_disk_usage(path)))  #782 (line in Coconut source)


# Programs:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(du)  #780 (line in Coconut source)


@_coconut_tco  #788 (line in Coconut source)
def _is_executable(path: str) -> bool:  #788 (line in Coconut source)
    if TYPE_CHECKING:  #788 (line in Coconut source)
        return _os.path.isfile(path) and _os.access(  #788 (line in Coconut source)
            path, _os.X_OK)  #789 (line in Coconut source)
    else:  #788 (line in Coconut source)
        _coconut_tail_operand_0 = _os.path.isfile(path)  #788 (line in Coconut source)
        if not _coconut_tail_operand_0:  #788 (line in Coconut source)
            return _coconut_tail_operand_0  #788 (line in Coconut source)
        return _coconut_tail_call_of(_os.access)(  #788 (line in Coconut source)
            path, _os.X_OK)  #789 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_executable)  #788 (line in Coconut source)


@_coconut_tco  #793 (line in Coconut source)
def whichAll(command: str) -> Shell[str]:  #793 (line in Coconut source)
    """whichAll :: FilePath -> Shell FilePath -- every program with this name that's on the PATH"""  #794 (line in Coconut source)
    return _coconut_tail_call_of(Shell)(lambda step: all(map(step, (  #795 (line in Coconut source)
        path for directory in _os.environ.get("PATH", "").split(_os.pathsep)  #796 (line in Coconut source)
        for path in [combine(directory, command),] if _is_executable(path)))))  #797 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(whichAll)  #793 (line in Coconut source)


@_coconut_tco  #801 (line in Coconut source)
def which(command: str) -> IO[Maybe[str]]:  #801 (line in Coconut source)
    """which :: MonadIO io => FilePath -> io (Maybe FilePath)"""  #802 (line in Coconut source)
    return _coconut_tail_call_of(fold)(limit(1, whichAll(command)), _F.head)  #803 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(which)  #801 (line in Coconut source)


@_coconut_tco  #806 (line in Coconut source)
def exit(code: ExitCode) -> IO[T.Any]:  #806 (line in Coconut source)
    """exit :: MonadIO io => ExitCode -> io a"""  #807 (line in Coconut source)
    return _coconut_tail_call_of(_any_monad)(exitWith(code))  #808 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(exit)  #806 (line in Coconut source)


def _raise(exc: BaseException) -> T.Any:  #811 (line in Coconut source)
    raise exc  #812 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_raise)  #811 (line in Coconut source)


@_coconut_tco  #815 (line in Coconut source)
def die(message: str) -> IO[T.Any]:  #815 (line in Coconut source)
    """die :: MonadIO io => Text -> io a -- raises an IOError"""  #816 (line in Coconut source)
    return _coconut_tail_call_of(_io)(lambda: _raise(OSError(message)))  #817 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(die)  #815 (line in Coconut source)


_coconut_typevar_M_0 = _coconut.typing.TypeVar("_coconut_typevar_M_0", infer_variance=True)  #820 (line in Coconut source)

@_coconut_tco  #824 (line in Coconut source)
def _coconut_op_U2e_U26_U26_U2e(first: _coconut_typevar_M_0, second: _coconut_typevar_M_0) -> _coconut_typevar_M_0:  #820 (line in Coconut source)
    """
    (.&&.) :: Monad m => m ExitCode -> m ExitCode -> m ExitCode
    -- the second command only if the first succeeds
    """  #824 (line in Coconut source)
    return _coconut_tail_call_of(first.__bind__)(lambda code: second if code == ExitSuccess() else pure(code))  # type: ignore  #825 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2e_U26_U26_U2e)  #820 (line in Coconut source)


_coconut_typevar_M_1 = _coconut.typing.TypeVar("_coconut_typevar_M_1", infer_variance=True)  #828 (line in Coconut source)

@_coconut_tco  #832 (line in Coconut source)
def _coconut_op_U2e_U7c_U7c_U2e(first: _coconut_typevar_M_1, second: _coconut_typevar_M_1) -> _coconut_typevar_M_1:  #828 (line in Coconut source)
    """
    (.||.) :: Monad m => m ExitCode -> m ExitCode -> m ExitCode
    -- the second command only if the first fails
    """  #832 (line in Coconut source)
    return _coconut_tail_call_of(first.__bind__)(lambda code: second if code != ExitSuccess() else pure(code))  # type: ignore  #833 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2e_U7c_U7c_U2e)  #828 (line in Coconut source)


class ProcFailed(Exception):  #836 (line in Coconut source)
    """data ProcFailed = ProcFailed {procCommand :: Text, procArguments :: [Text], procExitCode :: ExitCode}"""  #837 (line in Coconut source)

    def __init__(  #839 (line in Coconut source)
        self,  #840 (line in Coconut source)
        procCommand: str,  #841 (line in Coconut source)
        procArguments: T.List[str],  #842 (line in Coconut source)
        procExitCode: ExitCode  #843 (line in Coconut source)
        ) -> None:  #844 (line in Coconut source)
        super().__init__(procCommand, procArguments, procExitCode)  #845 (line in Coconut source)
        self.procCommand = procCommand  #846 (line in Coconut source)
        self.procArguments = procArguments  #847 (line in Coconut source)
        self.procExitCode = procExitCode  #848 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #848 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #848 (line in Coconut source)

class ShellFailed(Exception):  #851 (line in Coconut source)
    """data ShellFailed = ShellFailed {shellCommandLine :: Text, shellExitCode :: ExitCode}"""  #852 (line in Coconut source)

    def __init__(self, shellCommandLine: str, shellExitCode: ExitCode) -> None:  #854 (line in Coconut source)
        super().__init__(shellCommandLine, shellExitCode)  #855 (line in Coconut source)
        self.shellCommandLine = shellCommandLine  #856 (line in Coconut source)
        self.shellExitCode = shellExitCode  #857 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #857 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #857 (line in Coconut source)

def _gives(handle: T.Any, line: Line) -> bool:  #860 (line in Coconut source)
    """Writes a line, and whether whatever reads them is still there."""  #861 (line in Coconut source)
    try:  #862 (line in Coconut source)
        handle.write(line + "\n")  #863 (line in Coconut source)
        handle.flush()  #864 (line in Coconut source)
    except (BrokenPipeError, ValueError):  #865 (line in Coconut source)
        return False  #866 (line in Coconut source)
    return True  #867 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_gives)  #860 (line in Coconut source)


def _closed(handle: T.Any) -> (_coconut.typing.Tuple[()]):  #870 (line in Coconut source)
    try:  #871 (line in Coconut source)
        handle.close()  #872 (line in Coconut source)
    except (BrokenPipeError, ValueError):  #873 (line in Coconut source)
        return ()  #874 (line in Coconut source)
    return ()  #875 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_closed)  #870 (line in Coconut source)


@_coconut_tco  #878 (line in Coconut source)
def _feeding(handle: T.Any, s: Shell[Line]) -> IO[Unit]:  #878 (line in Coconut source)
    """Gives the lines of a Shell to a command, as long as it wants them."""  #879 (line in Coconut source)
    return _coconut_tail_call_of((finally_))(IO(lambda: (asShell(s).feed(_coconut_partial(_gives, handle)), ())[1]), IO(  #880 (line in Coconut source)
        lambda: _closed(handle)))  #881 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_feeding)  #878 (line in Coconut source)


_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #885 (line in Coconut source)

@_coconut_tco  #894 (line in Coconut source)
def _with_command(  #885 (line in Coconut source)
    cp: _P.CreateProcess,  #886 (line in Coconut source)
    s: Shell[Line],  #887 (line in Coconut source)
    use: _coconut.typing.Callable[[T.Any, T.Any, Async[Unit], _P.ProcessHandle], _coconut_typevar_R_0]) -> _coconut_typevar_R_0:  #888 (line in Coconut source)
    """
    Runs a command whose input is the lines of a Shell, and gives what it
    writes to, what gives it its input, and the command itself to a function,
    after which it's stopped, if it's still running.
    """  #894 (line in Coconut source)

    @_coconut_tco  #896 (line in Coconut source)
    def running(  #896 (line in Coconut source)
        stdin_: Maybe[T.Any],  #897 (line in Coconut source)
        out: Maybe[T.Any],  #898 (line in Coconut source)
        errors: Maybe[T.Any],  #899 (line in Coconut source)
        ph: _P.ProcessHandle  #900 (line in Coconut source)
        ) -> IO[_coconut_typevar_R_0]:  #901 (line in Coconut source)
        return _coconut_tail_call_of(withAsync)(_feeding(stdin_.x, s) if (isinstance)(stdin_, Just) else IO.__pure__(()), lambda feeder:  #902 (line in Coconut source)
            # (it's terminated before the feeder is, which could be waiting for it to read something)
            ((finally_)(IO(lambda: use(out, errors, feeder, ph)), _P.terminateProcess(ph))))  #904 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(running, None, lambda: {"Maybe": lambda: Maybe, "T": lambda: T,  #896 (line in Coconut source)
        "_P": lambda: _P,  #900 (line in Coconut source)
        "IO": lambda: IO, "_coconut_typevar_R_0": lambda: _coconut_typevar_R_0})  #901 (line in Coconut source)


    return _coconut_tail_call_of(unIO)(_P.withCreateProcess(cp, running))  #907 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_command)  #885 (line in Coconut source)


def _finished(feeder: Async[Unit], ph: _P.ProcessHandle) -> ExitCode:  #910 (line in Coconut source)
    """Waits for a command, whose exit code this is, unless there was an exception in making its input."""  #911 (line in Coconut source)
    code = unIO(_P.waitForProcess(ph))  #912 (line in Coconut source)
    _coconut_case_match_to_0 = unIO(poll(feeder))  #913 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #914 (line in Coconut source)
    if TYPE_CHECKING:  #914 (line in Coconut source)
        _coconut_match_set_name_exc = _coconut_sentinel  #914 (line in Coconut source)
        exc = _coconut_sentinel  #914 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just):  #914 (line in Coconut source)
        _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #914 (line in Coconut source)
        if _coconut_match_temp_2 is not None:  #914 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_temp_2[0]  #914 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_temp_3, Left):  #914 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_3, Left, 'Left', 1)  # type: _coconut_matched_fields  #914 (line in Coconut source)
                if _coconut_match_temp_4 is not None:  #914 (line in Coconut source)
                    _coconut_match_set_name_exc = _coconut_match_temp_4[0]  #914 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #914 (line in Coconut source)
    if _coconut_case_match_check_0:  #914 (line in Coconut source)
        exc = _coconut_match_set_name_exc  #914 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #914 (line in Coconut source)
        raise exc  #915 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #916 (line in Coconut source)
        return code  #917 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_finished)  #910 (line in Coconut source)


@_coconut_tco  #920 (line in Coconut source)
def _piped(cp: _P.CreateProcess, errors: bool=False) -> _P.CreateProcess:  #920 (line in Coconut source)
    return _coconut_tail_call_of(cp._replace)(  #920 (line in Coconut source)
        std_in=_P.CreatePipe(),  #921 (line in Coconut source)
        std_out=_P.CreatePipe(),  #922 (line in Coconut source)
        std_err=_P.CreatePipe() if errors else _P.Inherit())  #923 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_piped)  #920 (line in Coconut source)


@_coconut_tco  #927 (line in Coconut source)
def system(cp: _P.CreateProcess, s: Shell[Line]) -> IO[ExitCode]:  #927 (line in Coconut source)
    """
    system :: MonadIO io => CreateProcess -> Shell Line -> io ExitCode
    -- the most general way to run a command, whose std_in should be CreatePipe()
    """  #931 (line in Coconut source)
    return _coconut_tail_call_of(_io)(lambda: _with_command(cp, s, lambda _, _errors, feeder, ph: _finished(feeder, ph)))  #932 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(system)  #927 (line in Coconut source)


@_coconut_tco  #935 (line in Coconut source)
def systemStrict(cp: _P.CreateProcess, s: Shell[Line]) -> IO[(_coconut.typing.Tuple[ExitCode, str])]:  #935 (line in Coconut source)
    """systemStrict :: MonadIO io => CreateProcess -> Shell Line -> io (ExitCode, Text)"""  #936 (line in Coconut source)
    return _coconut_tail_call_of(_io)(lambda: _with_command(_piped(cp), s, _read_all))  #937 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(systemStrict)  #935 (line in Coconut source)


def _read_all(  #940 (line in Coconut source)
    out: T.Any,  #941 (line in Coconut source)
    _: T.Any,  #942 (line in Coconut source)
    feeder: Async[Unit],  #943 (line in Coconut source)
    ph: _P.ProcessHandle) -> (  #944 (line in Coconut source)
    _coconut.typing.Tuple[ExitCode, str]):  #945 (line in Coconut source)
    text = out.x.read()  #946 (line in Coconut source)
    return (_finished(feeder, ph), text)  #947 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_all)  #940 (line in Coconut source)


@_coconut_tco  #950 (line in Coconut source)
def systemStrictWithErr(  #950 (line in Coconut source)
    cp: _P.CreateProcess,  #951 (line in Coconut source)
    s: Shell[Line]  #952 (line in Coconut source)
    ) -> IO[(_coconut.typing.Tuple[ExitCode, str, str])]:  #953 (line in Coconut source)
    """systemStrictWithErr :: MonadIO io => CreateProcess -> Shell Line -> io (ExitCode, Text, Text)"""  #954 (line in Coconut source)
    return _coconut_tail_call_of(_io)(lambda: _with_command(_piped(cp, errors=True), s, _read_both))  #955 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(systemStrictWithErr)  #950 (line in Coconut source)


def _read_both(  #958 (line in Coconut source)
    out: T.Any,  #959 (line in Coconut source)
    errors: T.Any,  #960 (line in Coconut source)
    feeder: Async[Unit],  #961 (line in Coconut source)
    ph: _P.ProcessHandle) -> (  #962 (line in Coconut source)
    _coconut.typing.Tuple[ExitCode, str, str]):  #963 (line in Coconut source)
    reader = unIO(async_(IO(errors.x.read)))  #964 (line in Coconut source)
    code, text = _read_all(out, errors, feeder, ph)  #965 (line in Coconut source)
    return (code, text, unIO(_wait(reader)))  #966 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_both)  #958 (line in Coconut source)


def _succeeded(feeder: Async[Unit], ph: _P.ProcessHandle) -> bool:  #969 (line in Coconut source)
    """True, or it raises a command's exit code if it failed."""  #970 (line in Coconut source)
    code = _finished(feeder, ph)  #971 (line in Coconut source)
    if (isinstance)(code, ExitFailure):  #972 (line in Coconut source)
        unIO(exitWith(code))  #973 (line in Coconut source)
    return True  #974 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_succeeded)  #969 (line in Coconut source)


@_coconut_tco  #977 (line in Coconut source)
def stream(cp: _P.CreateProcess, s: Shell[Line]) -> Shell[Line]:  #977 (line in Coconut source)
    """
    stream :: CreateProcess -> Shell Line -> Shell Line
    -- the lines that a command writes, as it writes them; if it fails, then
    --  its exit code is raised after them
    """  #982 (line in Coconut source)
    return _coconut_tail_call_of(Shell)(lambda step: _with_command(_piped(cp), s, lambda out, _, feeder, ph: (  #983 (line in Coconut source)
        inhandle(out.x).feed(step) and _succeeded(feeder, ph))))  #984 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stream)  #977 (line in Coconut source)


@_coconut_tco  #988 (line in Coconut source)
def streamWithErr(cp: _P.CreateProcess, s: Shell[Line]) -> Shell[Either[Line, Line]]:  #988 (line in Coconut source)
    """
    streamWithErr :: CreateProcess -> Shell Line -> Shell (Either Line Line)
    -- with what it writes to stderr, as Lefts
    """  #992 (line in Coconut source)
    return _coconut_tail_call_of(Shell)(lambda step: _with_command(_piped(cp, errors=True), s, lambda out, errors, feeder, ph: (  #993 (line in Coconut source)
        _merged(  #994 (line in Coconut source)
            inhandle(out.x).__fmap__(Right),  #995 (line in Coconut source)
            inhandle(errors.x).__fmap__(Left),  #996 (line in Coconut source)
            _P.terminateProcess(ph)  #997 (line in Coconut source)
        ).feed(step)  #998 (line in Coconut source)
        and _succeeded(feeder, ph))))  #999 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(streamWithErr)  #988 (line in Coconut source)


@_coconut_tco  #1003 (line in Coconut source)
def _procs(command: str, args: _coconut.typing.Iterable[str]) -> _P.CreateProcess:  #1003 (line in Coconut source)
    return _coconut_tail_call_of(_P.proc(  #1003 (line in Coconut source)
        command, args  #1004 (line in Coconut source)
        )._replace)(std_in=_P.CreatePipe())  #1005 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_procs)  #1003 (line in Coconut source)


@_coconut_tco  #1008 (line in Coconut source)
def _shells(line: str) -> _P.CreateProcess:  #1008 (line in Coconut source)
    return _coconut_tail_call_of(_P.shell(line)._replace)(  #1008 (line in Coconut source)
        std_in=_P.CreatePipe())  #1009 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shells)  #1008 (line in Coconut source)


@_coconut_tco  #1013 (line in Coconut source)
def proc(command: str, args: _coconut.typing.Iterable[str], s: Shell[Line]) -> IO[ExitCode]:  #1013 (line in Coconut source)
    """
    proc :: MonadIO io => Text -> [Text] -> Shell Line -> io ExitCode
    -- runs a program with some arguments and its input (empty for none)
    """  #1017 (line in Coconut source)
    return _coconut_tail_call_of(system)(_procs(command, args), s)  #1018 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(proc)  #1013 (line in Coconut source)


@_coconut_tco  #1021 (line in Coconut source)
def shell(line: str, s: Shell[Line]) -> IO[ExitCode]:  #1021 (line in Coconut source)
    """
    shell :: MonadIO io => Text -> Shell Line -> io ExitCode
    -- runs a command line of the system's shell; proc is safer, as nothing in its arguments is special
    """  #1025 (line in Coconut source)
    return _coconut_tail_call_of(system)(_shells(line), s)  #1026 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shell)  #1021 (line in Coconut source)


@_coconut_tco  #1029 (line in Coconut source)
def procs(command: str, args: _coconut.typing.Iterable[str], s: Shell[Line]) -> IO[Unit]:  #1029 (line in Coconut source)
    """procs :: MonadIO io => Text -> [Text] -> Shell Line -> io () -- raises ProcFailed if it fails"""  #1030 (line in Coconut source)
    arguments_ = list(args)  #1031 (line in Coconut source)
    return _coconut_tail_call_of(_any_monad)(asIO(proc(command, arguments_, s)).__fmap__(  #1032 (line in Coconut source)
        lambda code: () if code == ExitSuccess() else _raise(  #1033 (line in Coconut source)
            ProcFailed(command, arguments_, code))))  #1034 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(procs)  #1029 (line in Coconut source)


@_coconut_tco  #1039 (line in Coconut source)
def shells(line: str, s: Shell[Line]) -> IO[Unit]:  #1039 (line in Coconut source)
    """shells :: MonadIO io => Text -> Shell Line -> io () -- raises ShellFailed if it fails"""  #1040 (line in Coconut source)
    return _coconut_tail_call_of(_any_monad)(asIO(shell(line, s)).__fmap__(  #1041 (line in Coconut source)
        lambda code: () if code == ExitSuccess() else _raise(ShellFailed(line, code))))  #1042 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shells)  #1039 (line in Coconut source)


@_coconut_tco  #1046 (line in Coconut source)
def inproc(command: str, args: _coconut.typing.Iterable[str], s: Shell[Line]) -> Shell[Line]:  #1046 (line in Coconut source)
    """inproc :: Text -> [Text] -> Shell Line -> Shell Line -- the lines that a program writes"""  #1047 (line in Coconut source)
    return _coconut_tail_call_of(stream)(_procs(command, args), s)  #1048 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inproc)  #1046 (line in Coconut source)


@_coconut_tco  #1051 (line in Coconut source)
def inshell(line: str, s: Shell[Line]) -> Shell[Line]:  #1051 (line in Coconut source)
    """inshell :: Text -> Shell Line -> Shell Line"""  #1052 (line in Coconut source)
    return _coconut_tail_call_of(stream)(_shells(line), s)  #1053 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inshell)  #1051 (line in Coconut source)


@_coconut_tco  #1056 (line in Coconut source)
def inprocWithErr(  #1056 (line in Coconut source)
    command: str,  #1057 (line in Coconut source)
    args: _coconut.typing.Iterable[str],  #1058 (line in Coconut source)
    s: Shell[Line]  #1059 (line in Coconut source)
    ) -> Shell[Either[Line, Line]]:  #1060 (line in Coconut source)
    """inprocWithErr :: Text -> [Text] -> Shell Line -> Shell (Either Line Line)"""  #1061 (line in Coconut source)
    return _coconut_tail_call_of(streamWithErr)(_procs(command, args), s)  #1062 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inprocWithErr)  #1056 (line in Coconut source)


@_coconut_tco  #1065 (line in Coconut source)
def inshellWithErr(line: str, s: Shell[Line]) -> Shell[Either[Line, Line]]:  #1065 (line in Coconut source)
    """inshellWithErr :: Text -> Shell Line -> Shell (Either Line Line)"""  #1066 (line in Coconut source)
    return _coconut_tail_call_of(streamWithErr)(_shells(line), s)  #1067 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inshellWithErr)  #1065 (line in Coconut source)


@_coconut_tco  #1070 (line in Coconut source)
def procStrict(command: str, args: _coconut.typing.Iterable[str], s: Shell[Line]) -> IO[(_coconut.typing.Tuple[ExitCode, str])]:  #1070 (line in Coconut source)
    """procStrict :: MonadIO io => Text -> [Text] -> Shell Line -> io (ExitCode, Text)"""  #1071 (line in Coconut source)
    return _coconut_tail_call_of(systemStrict)(_procs(command, args), s)  #1072 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(procStrict)  #1070 (line in Coconut source)


@_coconut_tco  #1075 (line in Coconut source)
def shellStrict(line: str, s: Shell[Line]) -> IO[(_coconut.typing.Tuple[ExitCode, str])]:  #1075 (line in Coconut source)
    """shellStrict :: MonadIO io => Text -> Shell Line -> io (ExitCode, Text)"""  #1076 (line in Coconut source)
    return _coconut_tail_call_of(systemStrict)(_shells(line), s)  #1077 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shellStrict)  #1075 (line in Coconut source)


@_coconut_tco  #1080 (line in Coconut source)
def procStrictWithErr(  #1080 (line in Coconut source)
    command: str,  #1081 (line in Coconut source)
    args: _coconut.typing.Iterable[str],  #1082 (line in Coconut source)
    s: Shell[Line]  #1083 (line in Coconut source)
    ) -> IO[(_coconut.typing.Tuple[ExitCode, str, str])]:  #1084 (line in Coconut source)
    """procStrictWithErr :: MonadIO io => Text -> [Text] -> Shell Line -> io (ExitCode, Text, Text)"""  #1085 (line in Coconut source)
    return _coconut_tail_call_of(systemStrictWithErr)(_procs(command, args), s)  #1086 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(procStrictWithErr)  #1080 (line in Coconut source)


@_coconut_tco  #1089 (line in Coconut source)
def shellStrictWithErr(line: str, s: Shell[Line]) -> IO[(_coconut.typing.Tuple[ExitCode, str, str])]:  #1089 (line in Coconut source)
    """shellStrictWithErr :: MonadIO io => Text -> Shell Line -> io (ExitCode, Text, Text)"""  #1090 (line in Coconut source)
    return _coconut_tail_call_of(systemStrictWithErr)(_shells(line), s)  #1091 (line in Coconut source)


# Concurrency:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shellStrictWithErr)  #1089 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #1097 (line in Coconut source)

@_coconut_tco  #1098 (line in Coconut source)
def fork(action: IO[_coconut_typevar_A_4]) -> Managed[Async[_coconut_typevar_A_4]]:  #1097 (line in Coconut source)
    """fork :: MonadManaged managed => IO a -> managed (Async a) -- cancelled after the block, if it's not done"""  #1098 (line in Coconut source)
    return _coconut_tail_call_of(using)(managed(lambda use: withAsync(asIO(action), use)))  #1099 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fork)  #1097 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #1102 (line in Coconut source)

@_coconut_tco  #1103 (line in Coconut source)
def wait(a: Async[_coconut_typevar_A_5]) -> IO[_coconut_typevar_A_5]:  #1102 (line in Coconut source)
    """wait :: MonadIO io => Async a -> io a"""  #1103 (line in Coconut source)
    return _coconut_tail_call_of(_any_monad)(_wait(a))  #1104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(wait)  #1102 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #1107 (line in Coconut source)

@_coconut_tco  #1108 (line in Coconut source)
def parallel(actions: _coconut.typing.Iterable[IO[_coconut_typevar_A_6]]) -> Shell[_coconut_typevar_A_6]:  #1107 (line in Coconut source)
    """parallel :: [IO a] -> Shell a -- does them all at once, and gives their results in order"""  #1108 (line in Coconut source)
    return _coconut_tail_call_of(Shell)(lambda step: unIO(bracket(  #1109 (line in Coconut source)
        IO(lambda: [unIO(async_(asIO(action))) for action in actions]),  #1110 (line in Coconut source)
        cancelMany,  #1111 (line in Coconut source)
        lambda running: IO(lambda: all((step(unIO(_wait(a))) for a in running))))))  #1112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parallel)  #1107 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #1116 (line in Coconut source)

@_coconut_tco  #1117 (line in Coconut source)
def _handing(slot: TMVar[Maybe[_coconut_typevar_A_7]], done: TVar[bool], x: Maybe[_coconut_typevar_A_7]) -> bool:  #1116 (line in Coconut source)
    """Waits until x is taken, or until nothing more is, and gives which of them it was."""  #1117 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(atomically(orElse(  #1118 (line in Coconut source)
        putTMVar(slot, x).__fmap__(const(True)),  #1119 (line in Coconut source)
        readTVar(done).__bind__(lambda stopped: pure(False) if stopped else _retry))))  #1120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_handing)  #1116 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #1124 (line in Coconut source)
_coconut_typevar_R_1 = _coconut.typing.TypeVar("_coconut_typevar_R_1", infer_variance=True)  #1124 (line in Coconut source)

@_coconut_tco  #1125 (line in Coconut source)
def _alongside(s: Shell[_coconut_typevar_A_8], use: _coconut.typing.Callable[[_coconut.typing.Callable[[], Maybe[_coconut_typevar_A_8]]], _coconut_typevar_R_1]) -> _coconut_typevar_R_1:  #1124 (line in Coconut source)
    """Runs a Shell in another thread, for a function that asks for its values one by one."""  #1125 (line in Coconut source)
    slot: TMVar[Maybe[_coconut_typevar_A_8]] = unIO(newEmptyTMVarIO)  #1126 (line in Coconut source)
    done: TVar[bool] = unIO(newTVarIO(False))  #1127 (line in Coconut source)
    giving = IO(  #1128 (line in Coconut source)
        lambda: (  #1129 (line in Coconut source)
            asShell(s).feed(lambda x: _handing(slot, done, Just(x))),  #1130 (line in Coconut source)
            _handing(slot, done, nothing)  #1131 (line in Coconut source)
        )[0])  #1132 (line in Coconut source)
    ask = lambda running: lambda: unIO(atomically(orElse(  #1134 (line in Coconut source)
        takeTMVar(slot), waitSTM(running).__fmap__(const(nothing)))))  #1135 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(withAsync(giving, lambda running:  #1137 (line in Coconut source)
        ((finally_)(IO(lambda: use(ask(running))), atomically(writeTVar(done, True))))))  #1138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_alongside)  #1124 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #1142 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #1142 (line in Coconut source)

@_coconut_tco  #1143 (line in Coconut source)
def paste(first: Shell[_coconut_typevar_A_9], second: Shell[_coconut_typevar_B_0]) -> Shell[(_coconut.typing.Tuple[_coconut_typevar_A_9, _coconut_typevar_B_0])]:  #1142 (line in Coconut source)
    """paste :: Shell a -> Shell b -> Shell (a, b) -- as zip does, running both at once"""  #1143 (line in Coconut source)
    return _coconut_tail_call_of(Shell)(lambda step: _alongside(second, _pasted(first, step)))  #1144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(paste)  #1142 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #1147 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #1147 (line in Coconut source)

def _pasted(first: Shell[_coconut_typevar_A_10], step: _coconut.typing.Callable[[(_coconut.typing.Tuple[_coconut_typevar_A_10, _coconut_typevar_B_1])], bool]) -> (_coconut.typing.Callable[[_coconut.typing.Callable[[], Maybe[_coconut_typevar_B_1]]], bool]):  #1147 (line in Coconut source)
    def use(ask: _coconut.typing.Callable[[], Maybe[_coconut_typevar_B_1]]) -> bool:  #1148 (line in Coconut source)
        # (whether step wants more is the only thing that matters in the end)
        answers = _deque([True,], maxlen=1)  #1150 (line in Coconut source)

        def each(x: _coconut_typevar_A_10) -> bool:  #1152 (line in Coconut source)
            y = ask()  #1153 (line in Coconut source)
            if (isinstance)(y, Just):  #1154 (line in Coconut source)
                answers.append(step((x, y.x)))  #1155 (line in Coconut source)
                return answers[0]  #1156 (line in Coconut source)
            return False  #1157 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(each, None, lambda: {"_coconut_typevar_A_10": lambda: _coconut_typevar_A_10, "bool": lambda: bool})  #1152 (line in Coconut source)


        asShell(first).feed(each)  #1159 (line in Coconut source)
        return answers[0]  #1160 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(use, None, lambda: {"_coconut": lambda: _coconut, "Maybe": lambda: Maybe, "_coconut_typevar_B_1": lambda: _coconut_typevar_B_1, "bool": lambda: bool})  #1148 (line in Coconut source)


    return use  #1162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pasted)  #1147 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #1165 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #1165 (line in Coconut source)

@_coconut_tco  #1166 (line in Coconut source)
def _merged(first: Shell[_coconut_typevar_A_11], second: Shell[_coconut_typevar_B_2], stop: IO[Unit]) -> Shell[_coconut.typing.Union[_coconut_typevar_A_11, _coconut_typevar_B_2]]:  #1165 (line in Coconut source)
    """The values of both, as they're made, and stop, which ends them, for when no more are wanted."""  #1166 (line in Coconut source)

    @_coconut_tco  #1168 (line in Coconut source)
    def feed(step: _coconut.typing.Callable[[_coconut.typing.Union[_coconut_typevar_A_11, _coconut_typevar_B_2]], bool]) -> bool:  #1168 (line in Coconut source)
        slot: TMVar[Maybe[_coconut.typing.Union[_coconut_typevar_A_11, _coconut_typevar_B_2]]] = unIO(newEmptyTMVarIO)  #1169 (line in Coconut source)
        done: TVar[bool] = unIO(newTVarIO(False))  #1170 (line in Coconut source)

        @_coconut_tco  #1172 (line in Coconut source)
        def giving(s: Shell[_coconut.typing.Union[_coconut_typevar_A_11, _coconut_typevar_B_2]]) -> IO[object]:  #1172 (line in Coconut source)
            return _coconut_tail_call_of((finally_))(IO(lambda: s.feed(lambda x: _handing(slot, done, Just(x)))), IO(  #1173 (line in Coconut source)
                lambda: _handing(slot, done, nothing)))  #1174 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(giving, None, lambda: {"Shell": lambda: Shell, "_coconut": lambda: _coconut, "_coconut_typevar_A_11": lambda: _coconut_typevar_A_11, "_coconut_typevar_B_2": lambda: _coconut_typevar_B_2, "IO": lambda: IO, "object": lambda: object})  #1172 (line in Coconut source)


        @_coconut_tco  #1177 (line in Coconut source)
        def taking(ended: int) -> bool:  #1177 (line in Coconut source)
            while True:  #1177 (line in Coconut source)
                if ended == 2:  #1178 (line in Coconut source)
                    return True  #1179 (line in Coconut source)
                x = unIO(atomically(takeTMVar(slot)))  #1180 (line in Coconut source)
                if (isinstance)(x, Just):  #1181 (line in Coconut source)
                    if step(x.x):  #1182 (line in Coconut source)
                        try:  #1182 (line in Coconut source)
                            _coconut_tre_check_0 = taking is _coconut_recursive_func_0  #1182 (line in Coconut source)
                        except _coconut.NameError:  #1182 (line in Coconut source)
                            _coconut_tre_check_0 = False  #1182 (line in Coconut source)
                        if _coconut_tre_check_0:  #1182 (line in Coconut source)
                            continue  #1182 (line in Coconut source)
                        else:  #1182 (line in Coconut source)
                            return _coconut_tail_call_of(taking)(ended)  #1182 (line in Coconut source)
                    return False  #1182 (line in Coconut source)
                try:  #1183 (line in Coconut source)
                    _coconut_tre_check_0 = taking is _coconut_recursive_func_0  #1183 (line in Coconut source)
                except _coconut.NameError:  #1183 (line in Coconut source)
                    _coconut_tre_check_0 = False  #1183 (line in Coconut source)
                if _coconut_tre_check_0:  #1183 (line in Coconut source)
                    (ended,) = (ended + 1,)  #1183 (line in Coconut source)
                    continue  #1183 (line in Coconut source)
                else:  #1183 (line in Coconut source)
                    return _coconut_tail_call_of(taking)(ended + 1)  #1183 (line in Coconut source)
                return None  #1177 (line in Coconut source)

        _coconut_recursive_func_0 = taking  #1177 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(taking, None, lambda: {"int": lambda: int, "bool": lambda: bool})  #1177 (line in Coconut source)


        return _coconut_tail_call_of(unIO)(withAsync(giving(first), lambda a: withAsync(giving(second), lambda b: ((finally_)((finally_)(IO(lambda: taking(0) and (unIO(_wait(a)), unIO(_wait(b)), True)[2]), atomically(writeTVar(done, True))), stop)))))  # type: ignore  #1185 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(feed, None, lambda: {"_coconut": lambda: _coconut, "_coconut_typevar_A_11": lambda: _coconut_typevar_A_11, "_coconut_typevar_B_2": lambda: _coconut_typevar_B_2, "bool": lambda: bool})  #1168 (line in Coconut source)


    return _coconut_tail_call_of(Shell)(feed)  #1190 (line in Coconut source)


# Changing Shells:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_merged)  #1165 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #1196 (line in Coconut source)

@_coconut_tco  #1197 (line in Coconut source)
def cat(shells_: _coconut.typing.Iterable[Shell[_coconut_typevar_A_12]]) -> Shell[_coconut_typevar_A_12]:  #1196 (line in Coconut source)
    """cat :: [Shell a] -> Shell a -- one after another"""  #1197 (line in Coconut source)
    return _coconut_tail_call_of(Shell)(lambda step: all((asShell(s).feed(step) for s in shells_)))  #1198 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cat)  #1196 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #1201 (line in Coconut source)

@_coconut_tco  #1202 (line in Coconut source)
def _filtered(pred: _coconut.typing.Callable[[_coconut_typevar_A_13], bool], s: Shell[_coconut_typevar_A_13]) -> Shell[_coconut_typevar_A_13]:  #1201 (line in Coconut source)
    return _coconut_tail_call_of(Shell)(lambda step: asShell(s).feed(lambda x: step(x) if pred(x) else True))  #1202 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_filtered)  #1201 (line in Coconut source)


@_coconut_tco  #1205 (line in Coconut source)
def grep(p: AsPattern[T.Any], s: Shell[Line]) -> Shell[Line]:  #1205 (line in Coconut source)
    """grep :: Pattern a -> Shell Line -> Shell Line -- the lines that match (all of the line: use has for a part)"""  #1206 (line in Coconut source)
    return _coconut_tail_call_of(grepText)(p, s)  #1207 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(grep)  #1205 (line in Coconut source)


@_coconut_tco  #1210 (line in Coconut source)
def grepText(p: AsPattern[T.Any], s: Shell[str]) -> Shell[str]:  #1210 (line in Coconut source)
    """grepText :: Pattern a -> Shell Text -> Shell Text"""  #1211 (line in Coconut source)
    return _coconut_tail_call_of(_filtered)(_coconut_partial(_matches, asPattern(p)), s)  #1212 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(grepText)  #1210 (line in Coconut source)


def _replaced(p: Pattern[str], line: str) -> T.Iterator[str]:  #1215 (line in Coconut source)
    """The parts of a line, with what matches replaced."""  #1216 (line in Coconut source)

    def next_part(at: int) -> _coconut.typing.Optional[(_coconut.typing.Tuple[str, int])]:  #1218 (line in Coconut source)
        if at >= len(line):  #1219 (line in Coconut source)
            return None  #1220 (line in Coconut source)
        found = next(iter(p.run(line, at, len(line))), None)  #1221 (line in Coconut source)
        return (line[at], at + 1) if found is None else found  #1222 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(next_part, None, lambda: {"int": lambda: int, "_coconut": lambda: _coconut, "str": lambda: str})  #1218 (line in Coconut source)


    return iter(unfold(next_part, 0))  #1224 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_replaced)  #1215 (line in Coconut source)


@_coconut_tco  #1227 (line in Coconut source)
def sed(p: AsPattern[str], s: Shell[Line]) -> Shell[Line]:  #1227 (line in Coconut source)
    """
    sed :: Pattern Text -> Shell Line -> Shell Line
    -- replaces every part of the lines that matches by what the pattern
    --  gives: sed("cat" |> text |> fmap$(const("dog")), lines)
    """  #1232 (line in Coconut source)
    pattern = asPattern(p)  #1233 (line in Coconut source)
    if _matches(pattern, ""):  #1234 (line in Coconut source)
        return _coconut_tail_call_of(asShell)(die("sed: the given pattern matches the empty string"))  # type: ignore  #1235 (line in Coconut source)
    return _coconut_tail_call_of(asShell(s).__bind__)(  #1236 (line in Coconut source)
        lambda line: select(textToLines("".join(_replaced(pattern, line)))))  #1237 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sed)  #1227 (line in Coconut source)


@_coconut_tco  #1241 (line in Coconut source)
def _replacing(p: Pattern[str], s: Shell[Line]) -> Shell[Line]:  #1241 (line in Coconut source)
    """Replaces the whole of each line that matches."""  #1242 (line in Coconut source)
    return _coconut_tail_call_of(asShell(s).__bind__)(lambda line: select(textToLines(next(iter(_results(p, line)), line))))  #1243 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_replacing)  #1241 (line in Coconut source)


@_coconut_tco  #1246 (line in Coconut source)
def sedPrefix(p: AsPattern[str], s: Shell[Line]) -> Shell[Line]:  #1246 (line in Coconut source)
    """sedPrefix :: Pattern Text -> Shell Line -> Shell Line -- only at the start of the lines"""  #1247 (line in Coconut source)
    return _coconut_tail_call_of(_replacing)(asPattern(p) * chars, s)  #1248 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sedPrefix)  #1246 (line in Coconut source)


@_coconut_tco  #1251 (line in Coconut source)
def sedSuffix(p: AsPattern[str], s: Shell[Line]) -> Shell[Line]:  #1251 (line in Coconut source)
    """sedSuffix :: Pattern Text -> Shell Line -> Shell Line -- only at the end of the lines"""  #1252 (line in Coconut source)
    return _coconut_tail_call_of(_replacing)(chars * p, s)  #1253 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sedSuffix)  #1251 (line in Coconut source)


@_coconut_tco  #1256 (line in Coconut source)
def sedEntire(p: AsPattern[str], s: Shell[Line]) -> Shell[Line]:  #1256 (line in Coconut source)
    """sedEntire :: Pattern Text -> Shell Line -> Shell Line -- only whole lines"""  #1257 (line in Coconut source)
    return _coconut_tail_call_of(_replacing)(asPattern(p), s)  #1258 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sedEntire)  #1256 (line in Coconut source)


@_coconut_tco  #1261 (line in Coconut source)
def onFiles(change: _coconut.typing.Callable[[Shell[str]], Shell[str]], paths: Shell[str]) -> Shell[str]:  #1261 (line in Coconut source)
    """
    onFiles :: (Shell Text -> Shell Text) -> Shell FilePath -> Shell FilePath
    -- (which are all strs here)
    """  #1265 (line in Coconut source)
    return _coconut_tail_call_of(change)(paths)  #1266 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(onFiles)  #1261 (line in Coconut source)


@_coconut_tco  #1269 (line in Coconut source)
def _update(change: _coconut.typing.Callable[[Shell[Line]], Shell[Line]], file: str) -> IO[Unit]:  #1269 (line in Coconut source)
    @_coconut_tco  #1270 (line in Coconut source)
    def replacing(temporary: (_coconut.typing.Tuple[str, _IO.Handle])) -> IO[Unit]:  #1270 (line in Coconut source)
        path, handle = temporary  #1271 (line in Coconut source)
        return _coconut_tail_call_of(IO)(lambda: (  #1272 (line in Coconut source)
            unIO(outhandle(handle, change(input(file)))),  #1273 (line in Coconut source)
            handle.close(),  #1274 (line in Coconut source)
            unIO(copymod(file, path)),  #1275 (line in Coconut source)
            _move(path, file)  #1276 (line in Coconut source)
            )[-1])  #1277 (line in Coconut source)

    # (it's in the same directory, so that it can be moved in one step)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(replacing, None, lambda: {"_coconut": lambda: _coconut, "str": lambda: str, "_IO": lambda: _IO, "IO": lambda: IO, "Unit": lambda: Unit})  #1270 (line in Coconut source)


    return _coconut_tail_call_of(with_)(mktemp(takeDirectory(file), "turtle"), replacing)  #1280 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_update)  #1269 (line in Coconut source)


@_coconut_tco  #1283 (line in Coconut source)
def update(change: _coconut.typing.Callable[[Shell[Line]], Shell[Line]], file: str) -> IO[Unit]:  #1283 (line in Coconut source)
    """
    update :: MonadIO io => (Shell Line -> Shell Line) -> FilePath -> io ()
    -- changes the lines of a file; it's replaced when all of them are done
    """  #1287 (line in Coconut source)
    return _coconut_tail_call_of(_any_monad)(_update(change, file))  #1288 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(update)  #1283 (line in Coconut source)


@_coconut_tco  #1291 (line in Coconut source)
def inplace(p: AsPattern[str], file: str) -> IO[Unit]:  #1291 (line in Coconut source)
    """inplace :: MonadIO io => Pattern Text -> FilePath -> io () -- sed, for a file"""  #1292 (line in Coconut source)
    return _coconut_tail_call_of(update)(_coconut_partial(sed, p), file)  #1293 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inplace)  #1291 (line in Coconut source)


@_coconut_tco  #1296 (line in Coconut source)
def inplacePrefix(p: AsPattern[str], file: str) -> IO[Unit]:  #1296 (line in Coconut source)
    """inplacePrefix :: MonadIO io => Pattern Text -> FilePath -> io ()"""  #1297 (line in Coconut source)
    return _coconut_tail_call_of(update)(_coconut_partial(sedPrefix, p), file)  #1298 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inplacePrefix)  #1296 (line in Coconut source)


@_coconut_tco  #1301 (line in Coconut source)
def inplaceSuffix(p: AsPattern[str], file: str) -> IO[Unit]:  #1301 (line in Coconut source)
    """inplaceSuffix :: MonadIO io => Pattern Text -> FilePath -> io ()"""  #1302 (line in Coconut source)
    return _coconut_tail_call_of(update)(_coconut_partial(sedSuffix, p), file)  #1303 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inplaceSuffix)  #1301 (line in Coconut source)


@_coconut_tco  #1306 (line in Coconut source)
def inplaceEntire(p: AsPattern[str], file: str) -> IO[Unit]:  #1306 (line in Coconut source)
    """inplaceEntire :: MonadIO io => Pattern Text -> FilePath -> io ()"""  #1307 (line in Coconut source)
    return _coconut_tail_call_of(update)(_coconut_partial(sedEntire, p), file)  #1308 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inplaceEntire)  #1306 (line in Coconut source)


@_coconut_tco  #1311 (line in Coconut source)
def _forever(step: _coconut.typing.Callable[[Unit], bool]) -> bool:  #1311 (line in Coconut source)
    while True:  #1311 (line in Coconut source)
        if not step(()):  #1312 (line in Coconut source)
            return False  #1313 (line in Coconut source)
        try:  #1314 (line in Coconut source)
            _coconut_tre_check_0 = _forever is _coconut_recursive_func_1  #1314 (line in Coconut source)
        except _coconut.NameError:  #1314 (line in Coconut source)
            _coconut_tre_check_0 = False  #1314 (line in Coconut source)
        if _coconut_tre_check_0:  #1314 (line in Coconut source)
            continue  #1314 (line in Coconut source)
        else:  #1314 (line in Coconut source)
            return _coconut_tail_call_of(_forever)(step)  #1314 (line in Coconut source)
        return None  #1311 (line in Coconut source)



_coconut_recursive_func_1 = _forever  #1311 (line in Coconut source)
#: endless :: Shell ()
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_forever)  #1311 (line in Coconut source)


endless: Shell[Unit] = Shell(_forever)  #1318 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1318 (line in Coconut source)

#: yes :: Shell Line -- "y", again and again
yes: Shell[Line] = endless.__fmap__(const("y"))  #1321 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1321 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #1324 (line in Coconut source)

@_coconut_tco  #1325 (line in Coconut source)
def nl(s: Shell[_coconut_typevar_A_14]) -> Shell[(_coconut.typing.Tuple[int, _coconut_typevar_A_14])]:  #1324 (line in Coconut source)
    """nl :: Num n => Shell a -> Shell (n, a) -- numbered from 0"""  #1325 (line in Coconut source)
    return _coconut_tail_call_of(scanning)(0, lambda n, x: (n + 1, [(n, x),], True), s)  #1326 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nl)  #1324 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #1329 (line in Coconut source)

@_coconut_tco  #1330 (line in Coconut source)
def limit(n: int, s: Shell[_coconut_typevar_A_15]) -> Shell[_coconut_typevar_A_15]:  #1329 (line in Coconut source)
    """limit :: Int -> Shell a -> Shell a -- the first n values, without making any more of them"""  #1330 (line in Coconut source)
    if n > 0:  #1331 (line in Coconut source)
        return _coconut_tail_call_of(scanning)(1, lambda i, x: (i + 1, [x,], i < n), s)  #1331 (line in Coconut source)
    return _coconut_tail_call_of(Shell)(const(True))  #1331 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(limit)  #1329 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #1334 (line in Coconut source)

@_coconut_tco  #1335 (line in Coconut source)
def limitWhile(pred: _coconut.typing.Callable[[_coconut_typevar_A_16], bool], s: Shell[_coconut_typevar_A_16]) -> Shell[_coconut_typevar_A_16]:  #1334 (line in Coconut source)
    """limitWhile :: (a -> Bool) -> Shell a -> Shell a"""  #1335 (line in Coconut source)
    return _coconut_tail_call_of(scanning)((), lambda _, x: ((), [x,], True) if pred(x) else ((), [], False), s)  #1336 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(limitWhile)  #1334 (line in Coconut source)


if TYPE_CHECKING:  #1339 (line in Coconut source)
    def _from_cache(file: str, found: _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]) -> Maybe[T.Any]:  #1339 (line in Coconut source)
        """The value in a line of a cache."""  #1339 (line in Coconut source)

        _coconut_case_instance_1 = _coconut.instance_of(Maybe, _coconut.typing.cast(Maybe, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #1342 (line in Coconut source)
        if _coconut.isinstance(found, _coconut.abc.Sequence) and not _coconut.isinstance(found, (_coconut.str, _coconut.bytes)) and _coconut.len(found) == 1 and _coconut.bool():  #1342 (line in Coconut source)
            _coconut_case_item_0 = found[0]  # pyright: ignore[reportGeneralTypeIssues]  #1342 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #1342 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 2  #1342 (line in Coconut source)
            _coconut_case_item_1 = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #1342 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_1, _coconut_case_instance_1)  #1342 (line in Coconut source)
            _coconut_case_item_2 = _coconut_case_item_0[1]  # pyright: ignore[reportGeneralTypeIssues]  #1342 (line in Coconut source)
            assert _coconut_case_item_2 == ""  #1342 (line in Coconut source)
            x = _coconut_case_item_1  #1342 (line in Coconut source)
            return x  #1342 (line in Coconut source)
        raise OSError(f"cache: Invalid data stored in {show(file)}")  #1344 (line in Coconut source)


else:  #1339 (line in Coconut source)
    @_coconut_match_params('2 file, found', {"file": 'str', "found": '_coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, str])]', "return": 'Maybe[T.Any]'})  #1339 (line in Coconut source)
    def _from_cache(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1339 (line in Coconut source)
        """The value in a line of a cache."""  #1339 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #1339 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1339 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1339 (line in Coconut source)
        if not _coconut_match_check_1:  #1342 (line in Coconut source)
            if _coconut_match_args_len == 2:  #1342 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1]  #1342 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_5) == 1):  #1342 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_temp_5[0]  #1342 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_6) == 2) and ((isinstance)(_coconut_match_temp_6[0], Maybe)) and (_coconut_match_temp_6[1] == ""):  #1342 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_6[0]  #1342 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1342 (line in Coconut source)
                            _coconut_match_check_1 = True  #1342 (line in Coconut source)
            if _coconut_match_check_1:  #1342 (line in Coconut source)
                x = _coconut_match_set_name_x  #1342 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #1342 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, [(x `isinstance` Maybe, "")])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1342 (line in Coconut source)

                return x  #1342 (line in Coconut source)

        if not _coconut_match_check_1:  #1343 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("file" not in _coconut_match_kwargs):  #1343 (line in Coconut source)
                _coconut_match_set_name_file = _coconut_match_args[0]  #1343 (line in Coconut source)
                if not _coconut_match_kwargs:  #1343 (line in Coconut source)
                    _coconut_match_check_1 = True  #1343 (line in Coconut source)
            if _coconut_match_check_1:  #1343 (line in Coconut source)
                file = _coconut_match_set_name_file  #1343 (line in Coconut source)

                raise OSError(f"cache: Invalid data stored in {show(file)}")  #1344 (line in Coconut source)



        if _coconut_match_check_1 is False:  #1339 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _from_cache', _coconut_match_args, _coconut_match_kwargs)  #1339 (line in Coconut source)




_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #1347 (line in Coconut source)

@_coconut_tco  #1352 (line in Coconut source)
def cache(file: str, s: Shell[_coconut_typevar_A_17]) -> Shell[_coconut_typevar_A_17]:  #1347 (line in Coconut source)
    """
    cache :: (Read a, Show a) => FilePath -> Shell a -> Shell a
    -- writes the values in a file, and only gets them from there if it's
    --  complete the next time
    """  #1352 (line in Coconut source)

    @_coconut_tco  #1354 (line in Coconut source)
    def feed(step: _coconut.typing.Callable[[_coconut_typevar_A_17], bool]) -> bool:  #1354 (line in Coconut source)
        cached: T.List[Maybe[_coconut_typevar_A_17]] = [  #1355 (line in Coconut source)
            _from_cache(file, reads(line)) for line in open(file).read().splitlines()  #1356 (line in Coconut source)
            ] if _os.path.isfile(file) else []  #1357 (line in Coconut source)
        if cached[-1:] == [nothing,]:  #1358 (line in Coconut source)
            return _coconut_tail_call_of(select([m.x for m in cached if (isinstance)(m, Just)]).feed)(step)  #1359 (line in Coconut source)
        with open(file, "w") as f:  #1360 (line in Coconut source)
            finished = asShell(s).feed(lambda x: (f.write(show(Just(x)) + "\n"), step(x))[1])  #1361 (line in Coconut source)
            if finished:  #1362 (line in Coconut source)
                f.write(show(nothing) + "\n")  #1363 (line in Coconut source)
        return finished  #1364 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(feed, None, lambda: {"_coconut": lambda: _coconut, "_coconut_typevar_A_17": lambda: _coconut_typevar_A_17, "bool": lambda: bool})  #1354 (line in Coconut source)


    return _coconut_tail_call_of(Shell)(feed)  #1366 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cache)  #1347 (line in Coconut source)


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #1369 (line in Coconut source)

def _single(found: T.List[_coconut_typevar_A_18]) -> _coconut_typevar_A_18:  #1369 (line in Coconut source)
    if len(found) != 1:  #1370 (line in Coconut source)
        raise OSError(_format(  #1371 (line in Coconut source)
            "single: expected 1 line of input but there were " + d % " lines of input",  #1372 (line in Coconut source)
            len(found)))  #1373 (line in Coconut source)
    return found[0]  #1375 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_single)  #1369 (line in Coconut source)


_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #1378 (line in Coconut source)

@_coconut_tco  #1379 (line in Coconut source)
def single(s: Shell[_coconut_typevar_A_19]) -> IO[_coconut_typevar_A_19]:  #1378 (line in Coconut source)
    """single :: MonadIO io => Shell a -> io a -- the only value, or it's an error"""  #1379 (line in Coconut source)
    return _coconut_tail_call_of(fold(s, _F.list).__fmap__)(_single)  #1380 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(single)  #1378 (line in Coconut source)


_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #1383 (line in Coconut source)

@_coconut_tco  #1384 (line in Coconut source)
def uniq(s: Shell[_coconut_typevar_A_20]) -> Shell[_coconut_typevar_A_20]:  #1383 (line in Coconut source)
    """uniq :: Eq a => Shell a -> Shell a -- without repeating a value right after itself"""  #1384 (line in Coconut source)
    return _coconut_tail_call_of(uniqOn)(ident, s)  #1385 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uniq)  #1383 (line in Coconut source)


_coconut_typevar_A_21 = _coconut.typing.TypeVar("_coconut_typevar_A_21", infer_variance=True)  #1388 (line in Coconut source)

@_coconut_tco  #1389 (line in Coconut source)
def uniqOn(key: _coconut.typing.Callable[[_coconut_typevar_A_21], T.Any], s: Shell[_coconut_typevar_A_21]) -> Shell[_coconut_typevar_A_21]:  #1388 (line in Coconut source)
    """uniqOn :: Eq b => (a -> b) -> Shell a -> Shell a"""  #1389 (line in Coconut source)
    return _coconut_tail_call_of(uniqBy)(lambda x, y: key(x) == key(y), s)  #1390 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uniqOn)  #1388 (line in Coconut source)


_coconut_typevar_A_22 = _coconut.typing.TypeVar("_coconut_typevar_A_22", infer_variance=True)  #1393 (line in Coconut source)

@_coconut_tco  #1394 (line in Coconut source)
def uniqBy(same: _coconut.typing.Callable[[_coconut_typevar_A_22, _coconut_typevar_A_22], bool], s: Shell[_coconut_typevar_A_22]) -> Shell[_coconut_typevar_A_22]:  #1393 (line in Coconut source)
    """uniqBy :: (a -> a -> Bool) -> Shell a -> Shell a -- same gets a value and the one before it"""  #1394 (line in Coconut source)
    return _coconut_tail_call_of(scanning)(  #1395 (line in Coconut source)
        nothing,  #1396 (line in Coconut source)
        lambda last, x: (  #1397 (line in Coconut source)
            Just(x), [] if (isinstance)(last, Just) and same(x, last.x) else [x,], True),  #1398 (line in Coconut source)
        s)  #1400 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uniqBy)  #1393 (line in Coconut source)


_coconut_typevar_A_23 = _coconut.typing.TypeVar("_coconut_typevar_A_23", infer_variance=True)  #1404 (line in Coconut source)

@_coconut_tco  #1405 (line in Coconut source)
def nub(s: Shell[_coconut_typevar_A_23]) -> Shell[_coconut_typevar_A_23]:  #1404 (line in Coconut source)
    """nub :: Ord a => Shell a -> Shell a -- without repeating any value"""  #1405 (line in Coconut source)
    return _coconut_tail_call_of(nubOn)(ident, s)  #1406 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nub)  #1404 (line in Coconut source)


_coconut_typevar_A_24 = _coconut.typing.TypeVar("_coconut_typevar_A_24", infer_variance=True)  #1409 (line in Coconut source)

@_coconut_tco  #1410 (line in Coconut source)
def nubOn(key: _coconut.typing.Callable[[_coconut_typevar_A_24], T.Any], s: Shell[_coconut_typevar_A_24]) -> Shell[_coconut_typevar_A_24]:  #1409 (line in Coconut source)
    """nubOn :: Ord b => (a -> b) -> Shell a -> Shell a"""  #1410 (line in Coconut source)
    return _coconut_tail_call_of(Shell)(  #1411 (line in Coconut source)
        lambda step:  #1412 (line in Coconut source)
            (lambda seen: asShell(s).feed(lambda x: step(x) if _is_new(seen, key(x)) else True)  #1413 (line in Coconut source)
        )(set()))  #1414 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nubOn)  #1409 (line in Coconut source)


def _is_new(seen: T.Set[T.Any], x: T.Any) -> bool:  #1418 (line in Coconut source)
    before = len(seen)  #1419 (line in Coconut source)
    seen.add(x)  # NOQA (a set of everything so far, copied each time, would make long Shells slow)  #1420 (line in Coconut source)
    return len(seen) > before  #1421 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_new)  #1418 (line in Coconut source)


_coconut_typevar_A_25 = _coconut.typing.TypeVar("_coconut_typevar_A_25", infer_variance=True)  #1424 (line in Coconut source)

@_coconut_tco  #1425 (line in Coconut source)
def sort(s: Shell[_coconut_typevar_A_25]) -> IO[T.List[_coconut_typevar_A_25]]:  #1424 (line in Coconut source)
    """sort :: (Functor io, MonadIO io, Ord a) => Shell a -> io [a]"""  #1425 (line in Coconut source)
    return _coconut_tail_call_of(fold(s, _F.list).__fmap__)(sorted)  # type: ignore  #1426 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sort)  #1424 (line in Coconut source)


_coconut_typevar_A_26 = _coconut.typing.TypeVar("_coconut_typevar_A_26", infer_variance=True)  #1429 (line in Coconut source)

@_coconut_tco  #1430 (line in Coconut source)
def sortOn(key: _coconut.typing.Callable[[_coconut_typevar_A_26], T.Any], s: Shell[_coconut_typevar_A_26]) -> IO[T.List[_coconut_typevar_A_26]]:  #1429 (line in Coconut source)
    """sortOn :: (Functor io, MonadIO io, Ord b) => (a -> b) -> Shell a -> io [a]"""  #1430 (line in Coconut source)
    return _coconut_tail_call_of(fold(s, _F.list).__fmap__)(lambda xs: sorted(xs, key=key))  #1431 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sortOn)  #1429 (line in Coconut source)


_coconut_typevar_A_27 = _coconut.typing.TypeVar("_coconut_typevar_A_27", infer_variance=True)  #1434 (line in Coconut source)

@_coconut_tco  #1435 (line in Coconut source)
def sortBy(cmp: _coconut.typing.Callable[[_coconut_typevar_A_27, _coconut_typevar_A_27], Ordering], s: Shell[_coconut_typevar_A_27]) -> IO[T.List[_coconut_typevar_A_27]]:  #1434 (line in Coconut source)
    """sortBy :: (Functor io, MonadIO io) => (a -> a -> Ordering) -> Shell a -> io [a]"""  #1435 (line in Coconut source)
    return _coconut_tail_call_of(fold(s, _F.list).__fmap__)(_coconut_partial(_sort_by, cmp))  # type: ignore  #1436 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sortBy)  #1434 (line in Coconut source)


def _split_after(before: str, text: str) -> (_coconut.typing.Tuple[str, T.List[Line], bool]):  #1439 (line in Coconut source)
    *lines, rest = textToLines(before + text)  #1440 (line in Coconut source)
    return (rest, lines, True)  #1441 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_split_after)  #1439 (line in Coconut source)


@_coconut_tco  #1444 (line in Coconut source)
def toLines(s: Shell[str]) -> Shell[Line]:  #1444 (line in Coconut source)
    """toLines :: Shell Text -> Shell Line -- the lines of text that's in pieces"""  #1445 (line in Coconut source)
    return _coconut_tail_call_of(scanning)("", _split_after, s, lambda rest: [rest,])  #1446 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toLines)  #1444 (line in Coconut source)


_coconut_typevar_A_28 = _coconut.typing.TypeVar("_coconut_typevar_A_28", infer_variance=True)  #1449 (line in Coconut source)
class _coconut_union_WithHeader(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_28]):  #1449 (line in Coconut source)
    """
    data WithHeader a = Header a | Row a a
    -- the first value, or another one with the first before it
    """  #1453 (line in Coconut source)
    __slots__ = ()  #1449 (line in Coconut source)
    if TYPE_CHECKING:  #1449 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_WithHeader[_coconut.typing.Any]], ...]]'  #1449 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_WithHeader[_coconut.typing.Any]]]'  #1449 (line in Coconut source)
    else:  #1449 (line in Coconut source)
        _coconut_union_variants = ('Header', 'Row')  #1449 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_WithHeader = _coconut.class_named(_coconut_py_str('WithHeader'))(_coconut_union_WithHeader)  #1449 (line in Coconut source)
if TYPE_CHECKING:  #1454 (line in Coconut source)
    class _coconut_data_fields_Header(_coconut.typing.Tuple['_coconut_typevar_A_28'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_28]):  #1454 (line in Coconut source)
        __match_args__ = ('value',)  #1454 (line in Coconut source)
        def __new__(cls, value: '_coconut_typevar_A_28'):  #1454 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #1454 (line in Coconut source)
        @_coconut.property  #1454 (line in Coconut source)
        def value(self) -> '_coconut_typevar_A_28':  #1454 (line in Coconut source)
            raise _coconut.NotImplementedError()  #1454 (line in Coconut source)
else:  #1454 (line in Coconut source)
    class _coconut_data_fields_Header(_coconut.NamedTuple("Header", [("value", '_coconut_typevar_A_28')]), _coconut.typing.Generic[_coconut_typevar_A_28]):  #1454 (line in Coconut source)
        __slots__ = ()  #1454 (line in Coconut source)
class Header(_coconut_union_WithHeader[_coconut_typevar_A_28], _coconut_data_fields_Header[_coconut_typevar_A_28], _coconut.union_variant):  #1454 (line in Coconut source)
    __slots__ = ()  #1454 (line in Coconut source)
    _coconut_is_data = True  #1454 (line in Coconut source)
    __match_args__ = ('value',)  #1454 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1454 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1454 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1454 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1454 (line in Coconut source)
    def __eq__(self, other):  #1454 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #1454 (line in Coconut source)
    def __hash__(self):  #1454 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #1454 (line in Coconut source)
    if not TYPE_CHECKING:  #1454 (line in Coconut source)
        value: _coconut_typevar_A_28  #1454 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1454 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1454 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1454 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1454 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1454 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value,) = _coconut.data_field_getters(1)  #1454 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1454 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value',))  #1454 (line in Coconut source)
if TYPE_CHECKING:  #1455 (line in Coconut source)
    class _coconut_data_fields_Row(_coconut.typing.Tuple['_coconut_typevar_A_28', '_coconut_typevar_A_28'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_28]):  #1455 (line in Coconut source)
        __match_args__ = ('first', 'value')  #1455 (line in Coconut source)
        def __new__(cls, first: '_coconut_typevar_A_28', value: '_coconut_typevar_A_28'):  #1455 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #1455 (line in Coconut source)
        @_coconut.property  #1455 (line in Coconut source)
        def first(self) -> '_coconut_typevar_A_28':  #1455 (line in Coconut source)
            raise _coconut.NotImplementedError()  #1455 (line in Coconut source)
        @_coconut.property  #1455 (line in Coconut source)
        def value(self) -> '_coconut_typevar_A_28':  #1455 (line in Coconut source)
            raise _coconut.NotImplementedError()  #1455 (line in Coconut source)
else:  #1455 (line in Coconut source)
    class _coconut_data_fields_Row(_coconut.NamedTuple("Row", [("first", '_coconut_typevar_A_28'), ("value", '_coconut_typevar_A_28')]), _coconut.typing.Generic[_coconut_typevar_A_28]):  #1455 (line in Coconut source)
        __slots__ = ()  #1455 (line in Coconut source)
class Row(_coconut_union_WithHeader[_coconut_typevar_A_28], _coconut_data_fields_Row[_coconut_typevar_A_28], _coconut.union_variant):  #1455 (line in Coconut source)
    __slots__ = ()  #1455 (line in Coconut source)
    _coconut_is_data = True  #1455 (line in Coconut source)
    __match_args__ = ('first', 'value')  #1455 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #1455 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #1455 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #1455 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #1455 (line in Coconut source)
    def __eq__(self, other):  #1455 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #1455 (line in Coconut source)
    def __hash__(self):  #1455 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #1455 (line in Coconut source)
    if not TYPE_CHECKING:  #1455 (line in Coconut source)
        first: _coconut_typevar_A_28  #1455 (line in Coconut source)
        value: _coconut_typevar_A_28  #1455 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #1455 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #1455 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #1455 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #1455 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #1455 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (first, value,) = _coconut.data_field_getters(2)  #1455 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #1455 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('first', 'value'))  #1455 (line in Coconut source)


if TYPE_CHECKING:  #1449 (line in Coconut source)
    WithHeader = _coconut.typing.Union[Header[_coconut_typevar_A_28], Row[_coconut_typevar_A_28]]  #1449 (line in Coconut source)
else:  #1449 (line in Coconut source)
    _coconut_union_WithHeader.__union_variants__ = (Header, Row)  #1449 (line in Coconut source)
    _coconut_union_WithHeader.__union__ = _coconut_union_WithHeader  #1449 (line in Coconut source)
    WithHeader = _coconut_union_WithHeader  #1449 (line in Coconut source)

_coconut_typevar_A_29 = _coconut.typing.TypeVar("_coconut_typevar_A_29", infer_variance=True)  #1458 (line in Coconut source)

@_coconut_tco  #1459 (line in Coconut source)
def header(s: Shell[_coconut_typevar_A_29]) -> Shell[WithHeader[_coconut_typevar_A_29]]:  #1458 (line in Coconut source)
    """header :: Shell a -> Shell (WithHeader a)"""  #1459 (line in Coconut source)
    return _coconut_tail_call_of(scanning)(nothing, _with_header, s)  #1460 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(header)  #1458 (line in Coconut source)


if TYPE_CHECKING:  #1463 (line in Coconut source)
    _coconut_typevar_A_30 = _coconut.typing.TypeVar("_coconut_typevar_A_30", infer_variance=True)  #1463 (line in Coconut source)
    def _with_header(first: Maybe[_coconut_typevar_A_30], x: _coconut_typevar_A_30) -> (_coconut.typing.Tuple[Maybe[_coconut_typevar_A_30], T.List[WithHeader[_coconut_typevar_A_30]], bool]):  #1463 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #1465 (line in Coconut source)
        if _coconut.isinstance(first, Just):  #1465 (line in Coconut source)
            _coconut_case_first_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(first))[0]  #1465 (line in Coconut source)
            return (Just(_coconut_case_first_0), [Row(_coconut_case_first_0, x),], True)  #1465 (line in Coconut source)
        return (Just(x), [Header(x),], True)  #1466 (line in Coconut source)


else:  #1463 (line in Coconut source)
    @_coconut_match_params('1 first, x')  #1463 (line in Coconut source)
    def _with_header(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1463 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #1463 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1463 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1463 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #1463 (line in Coconut source)
        if not _coconut_match_check_2:  #1465 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #1465 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #1465 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0]  #1465 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #1465 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_7, Just):  #1465 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_7, Just, 'Just', 1)  # type: _coconut_matched_fields  #1465 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_8  #1465 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #1465 (line in Coconut source)
                        _coconut_match_set_name_first = _coconut_match_temp_9[0]  #1465 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1465 (line in Coconut source)
                            _coconut_match_check_2 = True  #1465 (line in Coconut source)
            if _coconut_match_check_2:  #1465 (line in Coconut source)
                first = _coconut_match_set_name_first  #1465 (line in Coconut source)
                x = _coconut_match_set_name_x  #1465 (line in Coconut source)

                return (Just(first), [Row(first, x),], True)  #1465 (line in Coconut source)

        if not _coconut_match_check_2:  #1466 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #1466 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #1466 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #1466 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_10  #1466 (line in Coconut source)
                if not _coconut_match_kwargs:  #1466 (line in Coconut source)
                    _coconut_match_check_2 = True  #1466 (line in Coconut source)
            if _coconut_match_check_2:  #1466 (line in Coconut source)
                x = _coconut_match_set_name_x  #1466 (line in Coconut source)

                return (Just(x), [Header(x),], True)  #1466 (line in Coconut source)



        if _coconut_match_check_2 is False:  #1463 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _with_header[A]', _coconut_match_args, _coconut_match_kwargs)  #1463 (line in Coconut source)




def cut(p: AsPattern[T.Any], text: str) -> T.List[str]:  #1469 (line in Coconut source)
    """cut :: Pattern a -> Text -> [Text] -- what's between the parts that match"""  #1470 (line in Coconut source)
    pattern = asPattern(p)  #1471 (line in Coconut source)

    def next_field(start: _coconut.typing.Optional[int]) -> _coconut.typing.Optional[(_coconut.typing.Tuple[str, _coconut.typing.Optional[int]])]:  #1473 (line in Coconut source)
        if start is None:  #1474 (line in Coconut source)
            return None  #1475 (line in Coconut source)
        separators = (  #1476 (line in Coconut source)
            (at, after)  #1477 (line in Coconut source)
            for at in range(start, len(text) + 1)  #1478 (line in Coconut source)
            for _, after in _coconut_iter_getitem(pattern.run(text, at, len(text)), _coconut.slice(None, 1)))  #1479 (line in Coconut source)
        at, after = next(((i, j) for i, j in separators if j > i), (len(text), None))  #1481 (line in Coconut source)
        return (text[start:at], after)  #1482 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(next_field, None, lambda: {"_coconut": lambda: _coconut, "int": lambda: int, "str": lambda: str})  #1473 (line in Coconut source)


    return list(unfold(next_field, 0))  #1484 (line in Coconut source)


#: countChars :: Integral n => Fold Line n -- counting the newlines too
if not TYPE_CHECKING: _coconut_lazy_annotate_def(cut)  #1469 (line in Coconut source)


countChars: Fold[Line, int] = premap(lambda line: len(line) + 1, _F.sum)  #1488 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1488 (line in Coconut source)

#: countWords :: Integral n => Fold Line n
countWords: Fold[Line, int] = premap(lambda line: len(line.split()), _F.sum)  #1491 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1491 (line in Coconut source)

#: countLines :: Integral n => Fold Line n
countLines: Fold[Line, int] = genericLength  #1494 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1494 (line in Coconut source)


__all__ = ["_coconut_op_U2e_U26_U26_U2e", "_coconut_op_U2e_U7c_U7c_U2e",  #1497 (line in Coconut source)
    "echo",  #1500 (line in Coconut source)
    "err",  #1501 (line in Coconut source)
    "readline",  #1502 (line in Coconut source)
    "inhandle",  #1503 (line in Coconut source)
    "stdin",  #1504 (line in Coconut source)
    "input",  #1505 (line in Coconut source)
    "stdout",  #1506 (line in Coconut source)
    "stderr",  #1507 (line in Coconut source)
    "outhandle",  #1508 (line in Coconut source)
    "output",  #1509 (line in Coconut source)
    "append",  #1510 (line in Coconut source)
    "strict",  #1511 (line in Coconut source)
    "arguments",  #1512 (line in Coconut source)
    "export",  #1513 (line in Coconut source)
    "unset",  #1514 (line in Coconut source)
    "need",  #1515 (line in Coconut source)
    "env",  #1516 (line in Coconut source)
    "hostname",  #1517 (line in Coconut source)
    "cd",  #1518 (line in Coconut source)
    "pwd",  #1519 (line in Coconut source)
    "home",  #1520 (line in Coconut source)
    "pushd",  #1521 (line in Coconut source)
    "readlink",  #1522 (line in Coconut source)
    "realpath",  #1523 (line in Coconut source)
    "ls",  #1524 (line in Coconut source)
    "lstree",  #1525 (line in Coconut source)
    "lsif",  #1526 (line in Coconut source)
    "lsdepth",  #1527 (line in Coconut source)
    "find",  #1528 (line in Coconut source)
    "findtree",  #1529 (line in Coconut source)
    "mv",  #1530 (line in Coconut source)
    "mkdir",  #1531 (line in Coconut source)
    "mktree",  #1532 (line in Coconut source)
    "cp",  #1533 (line in Coconut source)
    "symlink",  #1534 (line in Coconut source)
    "isNotSymbolicLink",  #1535 (line in Coconut source)
    "cptree",  #1536 (line in Coconut source)
    "cptreeL",  #1537 (line in Coconut source)
    "rm",  #1538 (line in Coconut source)
    "rmdir",  #1539 (line in Coconut source)
    "rmtree",  #1540 (line in Coconut source)
    "testfile",  #1541 (line in Coconut source)
    "testdir",  #1542 (line in Coconut source)
    "testpath",  #1543 (line in Coconut source)
    "touch",  #1544 (line in Coconut source)
    "readonly",  #1545 (line in Coconut source)
    "writeonly",  #1546 (line in Coconut source)
    "appendonly",  #1547 (line in Coconut source)
    "mktempdir",  #1548 (line in Coconut source)
    "mktemp",  #1549 (line in Coconut source)
    "mktempfile",  #1550 (line in Coconut source)
    "Permissions",  #1551 (line in Coconut source)
    "chmod",  #1552 (line in Coconut source)
    "getmod",  #1553 (line in Coconut source)
    "setmod",  #1554 (line in Coconut source)
    "copymod",  #1555 (line in Coconut source)
    "readable",  #1556 (line in Coconut source)
    "nonreadable",  #1557 (line in Coconut source)
    "writable",  #1558 (line in Coconut source)
    "nonwritable",  #1559 (line in Coconut source)
    "executable",  #1560 (line in Coconut source)
    "nonexecutable",  #1561 (line in Coconut source)
    "ooo",  #1562 (line in Coconut source)
    "roo",  #1563 (line in Coconut source)
    "owo",  #1564 (line in Coconut source)
    "oox",  #1565 (line in Coconut source)
    "rwo",  #1566 (line in Coconut source)
    "rox",  #1567 (line in Coconut source)
    "owx",  #1568 (line in Coconut source)
    "rwx",  #1569 (line in Coconut source)
    "date",  #1570 (line in Coconut source)
    "datefile",  #1571 (line in Coconut source)
    "time",  #1572 (line in Coconut source)
    "sleep",  #1573 (line in Coconut source)
    "stat",  #1574 (line in Coconut source)
    "lstat",  #1575 (line in Coconut source)
    "fileSize",  #1576 (line in Coconut source)
    "accessTime",  #1577 (line in Coconut source)
    "modificationTime",  #1578 (line in Coconut source)
    "statusChangeTime",  #1579 (line in Coconut source)
    "isBlockDevice",  #1580 (line in Coconut source)
    "isCharacterDevice",  #1581 (line in Coconut source)
    "isNamedPipe",  #1582 (line in Coconut source)
    "isRegularFile",  #1583 (line in Coconut source)
    "isDirectory",  #1584 (line in Coconut source)
    "isSymbolicLink",  #1585 (line in Coconut source)
    "isSocket",  #1586 (line in Coconut source)
    "cmin",  #1587 (line in Coconut source)
    "cmax",  #1588 (line in Coconut source)
    "Size",  #1589 (line in Coconut source)
    "B",  #1590 (line in Coconut source)
    "KB",  #1591 (line in Coconut source)
    "MB",  #1592 (line in Coconut source)
    "GB",  #1593 (line in Coconut source)
    "TB",  #1594 (line in Coconut source)
    "KiB",  #1595 (line in Coconut source)
    "MiB",  #1596 (line in Coconut source)
    "GiB",  #1597 (line in Coconut source)
    "TiB",  #1598 (line in Coconut source)
    "bytes",  #1599 (line in Coconut source)
    "kilobytes",  #1600 (line in Coconut source)
    "megabytes",  #1601 (line in Coconut source)
    "gigabytes",  #1602 (line in Coconut source)
    "terabytes",  #1603 (line in Coconut source)
    "kibibytes",  #1604 (line in Coconut source)
    "mebibytes",  #1605 (line in Coconut source)
    "gibibytes",  #1606 (line in Coconut source)
    "tebibytes",  #1607 (line in Coconut source)
    "sz",  #1608 (line in Coconut source)
    "du",  #1609 (line in Coconut source)
    "whichAll",  #1610 (line in Coconut source)
    "which",  #1611 (line in Coconut source)
    "exit",  #1612 (line in Coconut source)
    "die",  #1613 (line in Coconut source)
    "ProcFailed",  #1614 (line in Coconut source)
    "ShellFailed",  #1615 (line in Coconut source)
    "system",  #1616 (line in Coconut source)
    "systemStrict",  #1617 (line in Coconut source)
    "systemStrictWithErr",  #1618 (line in Coconut source)
    "stream",  #1619 (line in Coconut source)
    "streamWithErr",  #1620 (line in Coconut source)
    "proc",  #1621 (line in Coconut source)
    "shell",  #1622 (line in Coconut source)
    "procs",  #1623 (line in Coconut source)
    "shells",  #1624 (line in Coconut source)
    "inproc",  #1625 (line in Coconut source)
    "inshell",  #1626 (line in Coconut source)
    "inprocWithErr",  #1627 (line in Coconut source)
    "inshellWithErr",  #1628 (line in Coconut source)
    "procStrict",  #1629 (line in Coconut source)
    "shellStrict",  #1630 (line in Coconut source)
    "procStrictWithErr",  #1631 (line in Coconut source)
    "shellStrictWithErr",  #1632 (line in Coconut source)
    "fork",  #1633 (line in Coconut source)
    "wait",  #1634 (line in Coconut source)
    "parallel",  #1635 (line in Coconut source)
    "paste",  #1636 (line in Coconut source)
    "cat",  #1637 (line in Coconut source)
    "grep",  #1638 (line in Coconut source)
    "grepText",  #1639 (line in Coconut source)
    "sed",  #1640 (line in Coconut source)
    "sedPrefix",  #1641 (line in Coconut source)
    "sedSuffix",  #1642 (line in Coconut source)
    "sedEntire",  #1643 (line in Coconut source)
    "onFiles",  #1644 (line in Coconut source)
    "update",  #1645 (line in Coconut source)
    "inplace",  #1646 (line in Coconut source)
    "inplacePrefix",  #1647 (line in Coconut source)
    "inplaceSuffix",  #1648 (line in Coconut source)
    "inplaceEntire",  #1649 (line in Coconut source)
    "endless",  #1650 (line in Coconut source)
    "yes",  #1651 (line in Coconut source)
    "nl",  #1652 (line in Coconut source)
    "limit",  #1653 (line in Coconut source)
    "limitWhile",  #1654 (line in Coconut source)
    "cache",  #1655 (line in Coconut source)
    "single",  #1656 (line in Coconut source)
    "uniq",  #1657 (line in Coconut source)
    "uniqOn",  #1658 (line in Coconut source)
    "uniqBy",  #1659 (line in Coconut source)
    "nub",  #1660 (line in Coconut source)
    "nubOn",  #1661 (line in Coconut source)
    "sort",  #1662 (line in Coconut source)
    "sortOn",  #1663 (line in Coconut source)
    "sortBy",  #1664 (line in Coconut source)
    "toLines",  #1665 (line in Coconut source)
    "WithHeader",  #1666 (line in Coconut source)
    "header",  #1667 (line in Coconut source)
    "cut",  #1668 (line in Coconut source)
    "countChars",  #1669 (line in Coconut source)
    "countWords",  #1670 (line in Coconut source)
    "countLines",  #1671 (line in Coconut source)
    "AsPattern",  #1672 (line in Coconut source)
    "FileStatus",  #1673 (line in Coconut source)
    "Header",  #1674 (line in Coconut source)
    "Row"]  #1675 (line in Coconut source)
