#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd576682a

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../../prelude-source/Development/Shake/Command.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Development.Shake.Command: running commands.

The first argument of cmd says what to get from the command, and the rest are
its command line: strings are split into words, and lists of strings aren't.

    cmd_("gcc -c", ["file with spaces.c"], "-o", [out])
    version = await cmd(Stdout, "gcc --version")
    code, errors = await cmd((Exit, Stderr), "gcc -c", [source])
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev36', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))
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



import os as _os  #12 (line in Coconut source)
import re as _re  #13 (line in Coconut source)
import signal as _signal  #14 (line in Coconut source)
import subprocess as _subprocess  #15 (line in Coconut source)
import sys as _sys  #16 (line in Coconut source)
import time as _time  #17 (line in Coconut source)
if TYPE_CHECKING:  #18 (line in Coconut source)
    import typing as T  #18 (line in Coconut source)
else:  #18 (line in Coconut source)
    try:  #18 (line in Coconut source)
        T = _coconut.typing  #18 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #18 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #18 (line in Coconut source)

from prelude.base.classes import bind  #20 (line in Coconut source)
from prelude.base.classes import fmap  #20 (line in Coconut source)
from prelude.base.classes import pure  #20 (line in Coconut source)
from prelude.base.classes import seqM  #20 (line in Coconut source)
from prelude.base.do_notation import do  #21 (line in Coconut source)
from prelude.base.foldable import mapM_  #22 (line in Coconut source)
from prelude.base.io import IO  #23 (line in Coconut source)
from prelude.base.types import Unit  #24 (line in Coconut source)
from prelude.base.types import Either  #24 (line in Coconut source)
from prelude.base.types import Left  #24 (line in Coconut source)
from prelude.base.types import Right  #24 (line in Coconut source)
from prelude.base.types import Just  #24 (line in Coconut source)
from prelude.base.types import Nothing  #24 (line in Coconut source)
from prelude.base.types import error  #24 (line in Coconut source)
from prelude.Control.Concurrent.Async import async_  #25 (line in Coconut source)
from prelude.Control.Concurrent.Async import wait  #25 (line in Coconut source)
from prelude.Control.Concurrent.Async import withAsync  #25 (line in Coconut source)
from prelude.Control.Exception import finally_  #26 (line in Coconut source)
from prelude.Control.Exception import mask  #26 (line in Coconut source)
from prelude.Control.Exception import onException  #26 (line in Coconut source)
from prelude.Control.Exception import throwIO  #26 (line in Coconut source)
from prelude.Data.Either import partitionEithers  #27 (line in Coconut source)
from prelude.Data.Traversable import mapM  #28 (line in Coconut source)
from prelude.Development.Shake.FilePath import takeBaseName  #29 (line in Coconut source)
from prelude.Development.Shake.Internal.Action import getShakeOptions  #30 (line in Coconut source)
from prelude.Development.Shake.Internal.Action import getVerbosity  #30 (line in Coconut source)
from prelude.Development.Shake.Internal.Action import putVerbose  #30 (line in Coconut source)
from prelude.Development.Shake.Internal.Action import quietly  #30 (line in Coconut source)
from prelude.Development.Shake.Internal.Action import traced  #30 (line in Coconut source)
from prelude.Development.Shake.Internal.CmdOption import AddEnv  #37 (line in Coconut source)
from prelude.Development.Shake.Internal.CmdOption import AddPath  #37 (line in Coconut source)
from prelude.Development.Shake.Internal.CmdOption import BinaryPipes  #37 (line in Coconut source)
from prelude.Development.Shake.Internal.CmdOption import CloseFileHandles  #37 (line in Coconut source)
from prelude.Development.Shake.Internal.CmdOption import CmdOption  #37 (line in Coconut source)
from prelude.Development.Shake.Internal.CmdOption import Cwd  #37 (line in Coconut source)
from prelude.Development.Shake.Internal.CmdOption import EchoStderr  #37 (line in Coconut source)
from prelude.Development.Shake.Internal.CmdOption import EchoStdout  #37 (line in Coconut source)
from prelude.Development.Shake.Internal.CmdOption import Env  #37 (line in Coconut source)
from prelude.Development.Shake.Internal.CmdOption import FileStderr  #37 (line in Coconut source)
from prelude.Development.Shake.Internal.CmdOption import FileStdin  #37 (line in Coconut source)
from prelude.Development.Shake.Internal.CmdOption import FileStdout  #37 (line in Coconut source)
from prelude.Development.Shake.Internal.CmdOption import InheritStdin  #37 (line in Coconut source)
from prelude.Development.Shake.Internal.CmdOption import NoProcessGroup  #37 (line in Coconut source)
from prelude.Development.Shake.Internal.CmdOption import RemEnv  #37 (line in Coconut source)
from prelude.Development.Shake.Internal.CmdOption import Shell  #37 (line in Coconut source)
from prelude.Development.Shake.Internal.CmdOption import Stdin  #37 (line in Coconut source)
from prelude.Development.Shake.Internal.CmdOption import StdinBS  #37 (line in Coconut source)
from prelude.Development.Shake.Internal.CmdOption import Timeout  #37 (line in Coconut source)
from prelude.Development.Shake.Internal.CmdOption import Traced  #37 (line in Coconut source)
from prelude.Development.Shake.Internal.CmdOption import UserCommand  #37 (line in Coconut source)
from prelude.Development.Shake.Internal.CmdOption import WithStderr  #37 (line in Coconut source)
from prelude.Development.Shake.Internal.CmdOption import WithStdout  #37 (line in Coconut source)
from prelude.Development.Shake.Internal.Monad import Action  #62 (line in Coconut source)
from prelude.Development.Shake.Internal.Monad import liftAction  #62 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import ShakeOptions  #63 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import Verbose  #63 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import Verbosity  #63 (line in Coconut source)
from prelude.System.Exit import ExitCode  #64 (line in Coconut source)
from prelude.System.Exit import ExitFailure  #64 (line in Coconut source)
from prelude.System.Exit import ExitSuccess  #64 (line in Coconut source)
from prelude.System.Process import ProcessHandle  #65 (line in Coconut source)
from prelude.System.Process import _new_group  #65 (line in Coconut source)
from prelude.System.Process import showCommandForUser  #65 (line in Coconut source)
from prelude.System.Time.Extra import sleep  #66 (line in Coconut source)


# What can be found out about a command:


class _Finished(_coconut.typing.NamedTuple("_Finished", [("popen", '_subprocess.Popen[bytes]'), ("code", 'ExitCode'), ("out", 'bytes'), ("err", 'bytes'), ("both", 'bytes'), ("seconds", 'float'), ("line", 'str'), ("binary", 'bool')])):  #72 (line in Coconut source)
    """A command that has run."""  #82 (line in Coconut source)


    __slots__ = ()  #72 (line in Coconut source)
    _coconut_is_data = True  #72 (line in Coconut source)
    __match_args__ = ('popen', 'code', 'out', 'err', 'both', 'seconds', 'line', 'binary')  #72 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #72 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #72 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #72 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #72 (line in Coconut source)
    def __eq__(self, other):  #72 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #72 (line in Coconut source)
    def __hash__(self):  #72 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #72 (line in Coconut source)
    if not TYPE_CHECKING:  #72 (line in Coconut source)
        popen: _subprocess.Popen[bytes]  #72 (line in Coconut source)
        code: ExitCode  #72 (line in Coconut source)
        out: bytes  #72 (line in Coconut source)
        err: bytes  #72 (line in Coconut source)
        both: bytes  #72 (line in Coconut source)
        seconds: float  #72 (line in Coconut source)
        line: str  #72 (line in Coconut source)
        binary: bool  #72 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #72 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #72 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #72 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #72 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #72 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (popen, code, out, err, both, seconds, line, binary,) = _coconut.data_field_getters(8)  #72 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #72 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('popen', 'code', 'out', 'err', 'both', 'seconds', 'line', 'binary'))  #72 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #85 (line in Coconut source)
if TYPE_CHECKING:  #85 (line in Coconut source)
    class _coconut_data_fields_CmdResult(_coconut.typing.Tuple['str', '_coconut.typing.Callable[[_Finished], _coconut_typevar_A_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #85 (line in Coconut source)
        __match_args__ = ('name', 'get')  #85 (line in Coconut source)
        def __new__(cls, name: 'str', get: '_coconut.typing.Callable[[_Finished], _coconut_typevar_A_0]'):  #85 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #85 (line in Coconut source)
        @_coconut.property  #85 (line in Coconut source)
        def name(self) -> 'str':  #85 (line in Coconut source)
            raise _coconut.NotImplementedError()  #85 (line in Coconut source)
        @_coconut.property  #85 (line in Coconut source)
        def get(self) -> '_coconut.typing.Callable[[_Finished], _coconut_typevar_A_0]':  #85 (line in Coconut source)
            raise _coconut.NotImplementedError()  #85 (line in Coconut source)
else:  #85 (line in Coconut source)
    class _coconut_data_fields_CmdResult(_coconut.typing.NamedTuple("CmdResult", [("name", 'str'), ("get", '_coconut.typing.Callable[[_Finished], _coconut_typevar_A_0]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #85 (line in Coconut source)
        __slots__ = ()  #85 (line in Coconut source)
class CmdResult(_coconut_data_fields_CmdResult[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #85 (line in Coconut source)
    """
    class CmdResult a
    -- something to get from a command: Exit, Stdout, StdoutTrim, Stderr,
    --  Stdouterr, CmdTime, CmdLine, or Process, or a tuple of them
    """  #90 (line in Coconut source)
    __slots__ = ()  #85 (line in Coconut source)
    _coconut_is_data = True  #85 (line in Coconut source)
    __match_args__ = ('name', 'get')  #85 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #85 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #85 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #85 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #85 (line in Coconut source)
    def __eq__(self, other):  #85 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #85 (line in Coconut source)
    def __hash__(self):  #85 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #85 (line in Coconut source)
    if not TYPE_CHECKING:  #85 (line in Coconut source)
        name: str  #85 (line in Coconut source)
        get: _coconut.typing.Callable[[_Finished], _coconut_typevar_A_0]  #85 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #85 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #85 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #85 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #85 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, get,) = _coconut.data_field_getters(2)  #85 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #85 (line in Coconut source)

    def __repr__(self) -> str:  #91 (line in Coconut source)
        return self.name  #91 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'get'))  #91 (line in Coconut source)

@_coconut_tco  #94 (line in Coconut source)
def _as_text(what: bytes, finished: _Finished) -> str:  #94 (line in Coconut source)
    _coconut_where_text_0 = what.decode("utf-8", "surrogateescape")  #96 (line in Coconut source)


#: the command's exit code, which isn't an error then
    if finished.binary or _os.name != "nt":  #95 (line in Coconut source)
        return _coconut_where_text_0  #95 (line in Coconut source)
    return _coconut_tail_call_of(_coconut_where_text_0.replace)("\r\n", "\n")  #95 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_as_text)  #94 (line in Coconut source)


Exit: CmdResult[ExitCode] = CmdResult("Exit", ((lambda _coconut_obj: _coconut_obj.code) if TYPE_CHECKING else _coconut.operator.attrgetter("code")))  #100 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #100 (line in Coconut source)

#: what it printed
Stdout: CmdResult[str] = CmdResult("Stdout", lambda x: _as_text(x.out, x))  #103 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #103 (line in Coconut source)

#: what it printed, without any whitespace around it
StdoutTrim: CmdResult[str] = CmdResult("StdoutTrim", lambda x: _as_text(x.out, x).strip())  #106 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #106 (line in Coconut source)

#: what it printed to its error output
Stderr: CmdResult[str] = CmdResult("Stderr", lambda x: _as_text(x.err, x))  #109 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #109 (line in Coconut source)

#: what it printed to both
Stdouterr: CmdResult[str] = CmdResult("Stdouterr", lambda x: _as_text(x.both, x))  #112 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #112 (line in Coconut source)

#: Stdout, Stderr, and Stdouterr as bytes
StdoutBS: CmdResult[bytes] = CmdResult("StdoutBS", ((lambda _coconut_obj: _coconut_obj.out) if TYPE_CHECKING else _coconut.operator.attrgetter("out")))  #115 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #115 (line in Coconut source)
StderrBS: CmdResult[bytes] = CmdResult("StderrBS", ((lambda _coconut_obj: _coconut_obj.err) if TYPE_CHECKING else _coconut.operator.attrgetter("err")))  #116 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #116 (line in Coconut source)
StdouterrBS: CmdResult[bytes] = CmdResult("StdouterrBS", ((lambda _coconut_obj: _coconut_obj.both) if TYPE_CHECKING else _coconut.operator.attrgetter("both")))  #117 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #117 (line in Coconut source)

#: how many seconds it took
CmdTime: CmdResult[float] = CmdResult("CmdTime", ((lambda _coconut_obj: _coconut_obj.seconds) if TYPE_CHECKING else _coconut.operator.attrgetter("seconds")))  #120 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #120 (line in Coconut source)

#: the command line
CmdLine: CmdResult[str] = CmdResult("CmdLine", ((lambda _coconut_obj: _coconut_obj.line) if TYPE_CHECKING else _coconut.operator.attrgetter("line")))  #123 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #123 (line in Coconut source)

#: the process itself, without waiting for it to finish
Process: CmdResult[ProcessHandle] = CmdResult("Process", lambda x: ProcessHandle(x.popen))  #126 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #126 (line in Coconut source)


# The arguments:


class _Params(_coconut.typing.NamedTuple("_Params", [("name", 'str'), ("results", 'T.Tuple[CmdResult[T.Any], ...]'), ("opts", 'T.Tuple[CmdOption, ...]'), ("command", 'T.List[str]')])):  #132 (line in Coconut source)
    """What to run, and what for."""  #133 (line in Coconut source)


    __slots__ = ()  #132 (line in Coconut source)
    _coconut_is_data = True  #132 (line in Coconut source)
    __match_args__ = ('name', 'results', 'opts', 'command')  #132 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #132 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #132 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #132 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #132 (line in Coconut source)
    def __eq__(self, other):  #132 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #132 (line in Coconut source)
    def __hash__(self):  #132 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #132 (line in Coconut source)
    if not TYPE_CHECKING:  #132 (line in Coconut source)
        name: str  #132 (line in Coconut source)
        results: T.Tuple[CmdResult[T.Any], ...]  #132 (line in Coconut source)
        opts: T.Tuple[CmdOption, ...]  #132 (line in Coconut source)
        command: T.List[str]  #132 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #132 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #132 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #132 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #132 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #132 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, results, opts, command,) = _coconut.data_field_getters(4)  #132 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #132 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'results', 'opts', 'command'))  #132 (line in Coconut source)

if TYPE_CHECKING:  #136 (line in Coconut source)
    @_coconut_tco  #136 (line in Coconut source)
    def _argument(arg: T.Any) -> T.List[Either[CmdOption, str]]:  #136 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #139 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #140 (line in Coconut source)
        if _coconut.isinstance(arg, str):  #138 (line in Coconut source)
            _coconut_case_arg_0 = arg  #138 (line in Coconut source)
            return list(map(Right, _coconut_case_arg_0.split()))  #138 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #139 (line in Coconut source)
        if _coconut.is_instance(arg, _coconut_case_instance_0):  #139 (line in Coconut source)
            return []  #139 (line in Coconut source)
        if _coconut.isinstance(arg, Just):  #140 (line in Coconut source)
            _coconut_case_arg_1 = _coconut.fields_of(Just)(arg)[0]  #140 (line in Coconut source)
            return _argument(_coconut_case_arg_1)  #140 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(CmdOption, _coconut.typing.cast(CmdOption, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #141 (line in Coconut source)
        if _coconut.is_instance(arg, _coconut_case_instance_1):  #141 (line in Coconut source)
            _coconut_case_arg_2 = arg  #141 (line in Coconut source)
            return [Left(_coconut_case_arg_2),]  #141 (line in Coconut source)
        args = arg  #142 (line in Coconut source)
        return [Left(arg) if (isinstance)(arg, CmdOption) else Right(arg) for arg in args]  #142 (line in Coconut source)


else:  #136 (line in Coconut source)
    @_coconut_tco  #136 (line in Coconut source)
    @_coconut_match_params('0 arg', {"arg": 'T.Any', "return": 'T.List[Either[CmdOption, str]]'})  #137 (line in Coconut source)
    def _argument(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #136 (line in Coconut source)

        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #136 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #136 (line in Coconut source)
        while True:  #136 (line in Coconut source)
            _coconut_match_check_0 = False  # type: _coconut.bool  #136 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #136 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #136 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #136 (line in Coconut source)
            if not _coconut_match_check_0:  #138 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #138 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("arg" in _coconut_match_kwargs)):  #138 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("arg")  #138 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_0, str):  #138 (line in Coconut source)
                        _coconut_match_set_name_arg = _coconut_match_temp_0  #138 (line in Coconut source)
                        if not _coconut_match_kwargs:  #138 (line in Coconut source)
                            _coconut_match_check_0 = True  #138 (line in Coconut source)
                if _coconut_match_check_0:  #138 (line in Coconut source)
                    arg = _coconut_match_set_name_arg  #138 (line in Coconut source)

                    return list(map(Right, arg.split()))  #138 (line in Coconut source)

            if not _coconut_match_check_0:  #139 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #139 (line in Coconut source)
                if _coconut_match_args_len == 1:  #139 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[0]  #139 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_1, Nothing):  #139 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_1, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #139 (line in Coconut source)
                        if _coconut_match_temp_2 is not None:  #139 (line in Coconut source)
                            if not _coconut_match_kwargs:  #139 (line in Coconut source)
                                _coconut_match_check_0 = True  #139 (line in Coconut source)
                if _coconut_match_check_0:  #139 (line in Coconut source)

                    return []  #139 (line in Coconut source)

            if not _coconut_match_check_0:  #140 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #140 (line in Coconut source)
                if _coconut_match_args_len == 1:  #140 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0]  #140 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_3, Just):  #140 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_3, Just, 'Just', 1)  # type: _coconut_matched_fields  #140 (line in Coconut source)
                        if _coconut_match_temp_4 is not None:  #140 (line in Coconut source)
                            _coconut_match_set_name_arg = _coconut_match_temp_4[0]  #140 (line in Coconut source)
                            if not _coconut_match_kwargs:  #140 (line in Coconut source)
                                _coconut_match_check_0 = True  #140 (line in Coconut source)
                if _coconut_match_check_0:  #140 (line in Coconut source)
                    arg = _coconut_match_set_name_arg  #140 (line in Coconut source)

                    try:  #140 (line in Coconut source)
                        _coconut_tre_check_0 = _argument is _coconut_recursive_func_0  #140 (line in Coconut source)
                    except _coconut.NameError:  #140 (line in Coconut source)
                        _coconut_tre_check_0 = False  #140 (line in Coconut source)
                    if _coconut_tre_check_0:  #140 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(arg)  #140 (line in Coconut source)
                        continue  #140 (line in Coconut source)
                    else:  #140 (line in Coconut source)
                        return _coconut_tail_call_of(_argument)(arg)  #140 (line in Coconut source)


            if not _coconut_match_check_0:  #141 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #141 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("arg" in _coconut_match_kwargs)):  #141 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("arg")  #141 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_5, CmdOption):  #141 (line in Coconut source)
                        _coconut_match_set_name_arg = _coconut_match_temp_5  #141 (line in Coconut source)
                        if not _coconut_match_kwargs:  #141 (line in Coconut source)
                            _coconut_match_check_0 = True  #141 (line in Coconut source)
                if _coconut_match_check_0:  #141 (line in Coconut source)
                    arg = _coconut_match_set_name_arg  #141 (line in Coconut source)

                    return [Left(arg),]  #141 (line in Coconut source)

            if not _coconut_match_check_0:  #142 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #142 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("args" in _coconut_match_kwargs)):  #142 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("args")  #142 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_6  #142 (line in Coconut source)
                    if not _coconut_match_kwargs:  #142 (line in Coconut source)
                        _coconut_match_check_0 = True  #142 (line in Coconut source)
                if _coconut_match_check_0:  #142 (line in Coconut source)
                    args = _coconut_match_set_name_args  #142 (line in Coconut source)

                    return [Left(arg) if (isinstance)(arg, CmdOption) else Right(arg) for arg in args]  #142 (line in Coconut source)



            if _coconut_match_check_0 is False:  #136 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _argument:', _coconut_match_args, _coconut_match_kwargs)  #136 (line in Coconut source)
            return None  #136 (line in Coconut source)

    _coconut_recursive_func_0 = _argument  #136 (line in Coconut source)



def _params(name: str, results: T.Any, args: T.Tuple[T.Any, ...]) -> _Params:  #145 (line in Coconut source)
    opts, command_line = partitionEithers(flatten(map(_argument, args)))  #146 (line in Coconut source)
    if not command_line:  #147 (line in Coconut source)
        raise error("Error, no executable or arguments given to Development.Shake.cmd")  #148 (line in Coconut source)
    return _Params(name, _as_results(results), tuple(opts), list(command_line))  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_params)  #145 (line in Coconut source)


def _as_results(results: T.Any) -> T.Tuple[CmdResult[T.Any], ...]:  #152 (line in Coconut source)
    return (results,) if (isinstance)(results, CmdResult) else tuple(results)  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_as_results)  #152 (line in Coconut source)


@_coconut_tco  #156 (line in Coconut source)
def _results_of(results: T.Any, finished: _Finished) -> T.Any:  #156 (line in Coconut source)
    if (isinstance)(results, CmdResult):  #157 (line in Coconut source)
        return _coconut_tail_call_of(results.get)(finished)  #157 (line in Coconut source)
    return tuple((result.get(finished) for result in results))  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_results_of)  #156 (line in Coconut source)


def _shown_command(args: T.List[str]) -> str:  #160 (line in Coconut source)
    return " ".join(  #161 (line in Coconut source)
        (arg if arg and not _re.search(r"[\s\"']" if _os.name == "nt" else r"[\s\"'\\]", arg)  #162 (line in Coconut source)
        else showCommandForUser(arg, [])  #163 (line in Coconut source)
        for arg in args))  #164 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shown_command)  #160 (line in Coconut source)


def _last(tp: type, opts: _coconut.typing.Iterable[CmdOption], default: T.Any) -> T.Any:  #168 (line in Coconut source)
    """What's in the last option of a type."""  #169 (line in Coconut source)
    return (lambda found: found[-1] if found else default)([T.cast(T.Any, opt)[0] for opt in opts if (isinstance)(opt, tp)])  #170 (line in Coconut source)


# In an action:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_last)  #168 (line in Coconut source)


@_coconut_tco  #176 (line in Coconut source)
def _run_action(params: _Params) -> Action[_coconut.typing.Optional[_Finished]]:  #176 (line in Coconut source)
    return _coconut_tail_call_of((bind))(getShakeOptions, (lambda opts: (bind)(getVerbosity, _coconut_partial(_run_with,  #177 (line in Coconut source)
        opts, params._replace(opts=(*opts.shakeCommandOptions, *params.opts))))))  #178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_action)  #176 (line in Coconut source)


if TYPE_CHECKING:  #182 (line in Coconut source)
    @_coconut_tco  #182 (line in Coconut source)
    def _run_with(opts: ShakeOptions, params: _Params, verbosity: Verbosity) -> Action[_coconut.typing.Optional[_Finished]]:  #182 (line in Coconut source)

        if not params.results and not opts.shakeRunCommands:  #184 (line in Coconut source)
            return pure(None)  #184 (line in Coconut source)
        _coconut_where_cwd_0 = _last(Cwd, params.opts, None)  #188 (line in Coconut source)
        _coconut_where_directory_0 = "" if _coconut_where_cwd_0 is None else f"cd {_coconut_where_cwd_0}; "  #189 (line in Coconut source)
        _coconut_where_name_0 = _last(Traced, params.opts, takeBaseName(  #190 (line in Coconut source)
            params.command[0].split()[0] if Shell() in params.opts else params.command[0]))  #191 (line in Coconut source)
        _coconut_where_act_0 = traced(_coconut_where_name_0, _run_command(params)) if _coconut_where_name_0 else liftAction(_run_command(params))  #193 (line in Coconut source)


# Running a command:


        return (seqM)(putVerbose(_coconut_where_directory_0 + _last(UserCommand, params.opts, _shown_command(params.command))), (  #185 (line in Coconut source)
            quietly(_coconut_where_act_0) if verbosity >= Verbose() else _coconut_where_act_0))  #186 (line in Coconut source)

else:  #182 (line in Coconut source)
    @_coconut_tco  #182 (line in Coconut source)
    @_coconut_match_params('0 opts, params, verbosity', {"opts": 'ShakeOptions', "params": '_Params', "verbosity": 'Verbosity', "return": 'Action[_coconut.typing.Optional[_Finished]]'})  #183 (line in Coconut source)
    def _run_with(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #182 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #182 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #182 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #182 (line in Coconut source)
        if not _coconut_match_check_1:  #184 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("opts" not in _coconut_match_kwargs) and ("params" not in _coconut_match_kwargs):  #184 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_args[0]  #184 (line in Coconut source)
                _coconut_match_set_name_params = _coconut_match_args[1]  #184 (line in Coconut source)
                if not _coconut_match_kwargs:  #184 (line in Coconut source)
                    _coconut_match_check_1 = True  #184 (line in Coconut source)
            if _coconut_match_check_1:  #184 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #184 (line in Coconut source)
                params = _coconut_match_set_name_params  #184 (line in Coconut source)
                if not params.results and not opts.shakeRunCommands:  #184 (line in Coconut source)

                    return _coconut_tail_call_of(pure)(None)  #184 (line in Coconut source)
                else:  #184 (line in Coconut source)
                    _coconut_match_check_1 = False  #184 (line in Coconut source)

        if not _coconut_match_check_1:  #185 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("params" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("verbosity" in _coconut_match_kwargs)):  #185 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("params")  #185 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("verbosity")  #185 (line in Coconut source)
                _coconut_match_set_name_params = _coconut_match_temp_7  #185 (line in Coconut source)
                _coconut_match_set_name_verbosity = _coconut_match_temp_8  #185 (line in Coconut source)
                if not _coconut_match_kwargs:  #185 (line in Coconut source)
                    _coconut_match_check_1 = True  #185 (line in Coconut source)
            if _coconut_match_check_1:  #185 (line in Coconut source)
                params = _coconut_match_set_name_params  #185 (line in Coconut source)
                verbosity = _coconut_match_set_name_verbosity  #185 (line in Coconut source)

                _coconut_where_cwd_0 = _last(Cwd, params.opts, None)  #188 (line in Coconut source)
                _coconut_where_directory_0 = "" if _coconut_where_cwd_0 is None else f"cd {_coconut_where_cwd_0}; "  #189 (line in Coconut source)
                _coconut_where_name_0 = _last(Traced, params.opts, takeBaseName(  #190 (line in Coconut source)
                    params.command[0].split()[0] if Shell() in params.opts else params.command[0]))  #191 (line in Coconut source)
                _coconut_where_act_0 = traced(_coconut_where_name_0, _run_command(params)) if _coconut_where_name_0 else liftAction(_run_command(params))  #193 (line in Coconut source)





                return _coconut_tail_call_of((seqM))(putVerbose(_coconut_where_directory_0 + _last(UserCommand, params.opts, _shown_command(params.command))), (  #185 (line in Coconut source)
                    quietly(_coconut_where_act_0) if verbosity >= Verbose() else _coconut_where_act_0))  #186 (line in Coconut source)


        if _coconut_match_check_1 is False:  #182 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _run_with:', _coconut_match_args, _coconut_match_kwargs)  #182 (line in Coconut source)




def _environment(opts: T.Tuple[CmdOption, ...]) -> _coconut.typing.Optional[T.Dict[str, str]]:  #199 (line in Coconut source)
    if not any(((isinstance)(opt, (Env, AddEnv, RemEnv, AddPath)) for opt in opts)):  #200 (line in Coconut source)
        return None  #201 (line in Coconut source)
    given = [variable for opt in opts if (isinstance)(opt, Env) for variable in opt.variables]  #202 (line in Coconut source)
    removed = {opt.name for opt in opts if (isinstance)(opt, RemEnv)}  #203 (line in Coconut source)
    added = {opt.name: opt.value for opt in opts if (isinstance)(opt, AddEnv)}  #204 (line in Coconut source)
    kept = {name: value for name, value in (given or _os.environ.items()) if name not in removed} | added  #205 (line in Coconut source)
    paths = [opt for opt in opts if (isinstance)(opt, AddPath)]  #206 (line in Coconut source)
    name = next((name for name in kept if (name.upper() if _os.name == "nt" else name) == "PATH"), "PATH")  #207 (line in Coconut source)
    return kept if not paths else kept | {name: _os.pathsep.join([  #208 (line in Coconut source)
        *(directory for path in reversed(paths) for directory in path.before),  #209 (line in Coconut source)
        *filter(None, [kept.get(name),]),  #210 (line in Coconut source)
        *(directory for path in paths for directory in path.after)])}  #211 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_environment)  #199 (line in Coconut source)


if TYPE_CHECKING:  #215 (line in Coconut source)
    _Sink = _coconut.TypeAliasType("_Sink", '_coconut.typing.Callable[[bytes], T.Any]')  # type: _coconut.typing.TypeAlias  #215 (line in Coconut source)
else:  #215 (line in Coconut source)
    _Sink = _coconut_type_alias('_Sink', '_coconut.typing.Callable[[bytes], T.Any]', _coconut.globals())  #215 (line in Coconut source)



def _echo(stream: T.TextIO, what: bytes) -> None:  #218 (line in Coconut source)
    if hasattr(stream, "buffer"):  #219 (line in Coconut source)
        stream.flush()  #220 (line in Coconut source)
        stream.buffer.write(what)  #221 (line in Coconut source)
    else:  #222 (line in Coconut source)
        stream.write(what.decode("utf-8", "replace"))  #223 (line in Coconut source)
    stream.flush()  #224 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_echo)  #218 (line in Coconut source)


class _Output(_coconut.typing.NamedTuple("_Output", [("echo", '_coconut.typing.Optional[T.TextIO]'), ("files", 'T.Tuple[T.BinaryIO, ...]'), ("buffers", 'T.Tuple[T.List[bytes], ...]')])):  #227 (line in Coconut source)
    """Where something that a command prints goes."""  #228 (line in Coconut source)
    __slots__ = ()  #227 (line in Coconut source)
    _coconut_is_data = True  #227 (line in Coconut source)
    __match_args__ = ('echo', 'files', 'buffers')  #227 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #227 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #227 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #227 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #227 (line in Coconut source)
    def __eq__(self, other):  #227 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #227 (line in Coconut source)
    def __hash__(self):  #227 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #227 (line in Coconut source)
    if not TYPE_CHECKING:  #227 (line in Coconut source)
        echo: _coconut.typing.Optional[T.TextIO]  #227 (line in Coconut source)
        files: T.Tuple[T.BinaryIO, ...]  #227 (line in Coconut source)
        buffers: T.Tuple[T.List[bytes], ...]  #227 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #227 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #227 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #227 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #227 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #227 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (echo, files, buffers,) = _coconut.data_field_getters(3)  #227 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #227 (line in Coconut source)

    def sinks(self) -> T.List[_Sink]:  #229 (line in Coconut source)
        return [*([_coconut_partial(_echo, self.echo),] if self.echo is not None else []), *map(((lambda _coconut_obj: _coconut_obj.write) if TYPE_CHECKING else _coconut.operator.attrgetter("write")), self.files), *map(((lambda _coconut_obj: _coconut_obj.append) if TYPE_CHECKING else _coconut.operator.attrgetter("append")), self.buffers)]  #230 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('echo', 'files', 'buffers'))  #229 (line in Coconut source)

if TYPE_CHECKING:  #234 (line in Coconut source)
    def _output_handle(output: _Output) -> T.Any:  #234 (line in Coconut source)
# (without copying anything, if possible)
        if _coconut.isinstance(output, _Output) and output.echo is None and _coconut.isinstance(output.files, _coconut.abc.Sequence) and not _coconut.isinstance(output.files, (_coconut.str, _coconut.bytes)) and _coconut.len(output.files) == 0 and _coconut.isinstance(output.buffers, _coconut.abc.Sequence) and not _coconut.isinstance(output.buffers, (_coconut.str, _coconut.bytes)) and _coconut.len(output.buffers) == 0 and _coconut.bool():  #237 (line in Coconut source)
            return _subprocess.DEVNULL  #237 (line in Coconut source)
        if _coconut.isinstance(output, _Output) and output.echo is None and _coconut.isinstance(output.files, _coconut.abc.Sequence) and not _coconut.isinstance(output.files, (_coconut.str, _coconut.bytes)) and _coconut.len(output.files) == 1 and _coconut.isinstance(output.buffers, _coconut.abc.Sequence) and not _coconut.isinstance(output.buffers, (_coconut.str, _coconut.bytes)) and _coconut.len(output.buffers) == 0 and _coconut.bool():  #238 (line in Coconut source)
            file = output.files[0]  # pyright: ignore[reportGeneralTypeIssues]  #238 (line in Coconut source)
            return file  #238 (line in Coconut source)
        if _coconut.isinstance(output, _Output) and _coconut.isinstance(output.files, _coconut.abc.Sequence) and not _coconut.isinstance(output.files, (_coconut.str, _coconut.bytes)) and _coconut.len(output.files) == 0 and _coconut.isinstance(output.buffers, _coconut.abc.Sequence) and not _coconut.isinstance(output.buffers, (_coconut.str, _coconut.bytes)) and _coconut.len(output.buffers) == 0 and _coconut.bool():  #239 (line in Coconut source)
            echo = _coconut_sentinel  #239 (line in Coconut source)
            if echo is not None:  #239 (line in Coconut source)
                return None  #239 (line in Coconut source)
        return _subprocess.PIPE  #240 (line in Coconut source)


else:  #234 (line in Coconut source)
    @_coconut_match_params('1 output', {"output": '_Output', "return": 'T.Any'})  #234 (line in Coconut source)
    def _output_handle(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #234 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #234 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #234 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #234 (line in Coconut source)
        if not _coconut_match_check_2:  #237 (line in Coconut source)
            if _coconut_match_args_len == 1:  #237 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #237 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, _Output):  #237 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_temp_9 if _coconut_type(_coconut_match_temp_9) is _Output and _coconut.len(_coconut_match_temp_9) == 3 else _coconut_match_data_fields(_coconut_match_temp_9, _Output, '_Output', 3)  #237 (line in Coconut source)
                    if (_coconut_match_temp_10 is not None) and (_coconut_match_temp_10[0] is None):  #237 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_temp_10[1]  #237 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_match_temp_10[2]  #237 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list) or _coconut.isinstance(_coconut_match_temp_11, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_11) == 0) and ((_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list) or _coconut.isinstance(_coconut_match_temp_12, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_12) == 0):  #237 (line in Coconut source)
                            if not _coconut_match_kwargs:  #237 (line in Coconut source)
                                _coconut_match_check_2 = True  #237 (line in Coconut source)
            if _coconut_match_check_2:  #237 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_11, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_12, _coconut.str_like_types)):  #237 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _output_handle:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #237 (line in Coconut source)

                return _subprocess.DEVNULL  #237 (line in Coconut source)

        if not _coconut_match_check_2:  #238 (line in Coconut source)
            if not TYPE_CHECKING:  #238 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], _Output)) if _coconut_match_args_len == 1 else False  #238 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #238 (line in Coconut source)
                if _coconut_match_args_len == 1:  #238 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[0]  #238 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_13, _Output):  #238 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_temp_13 if _coconut_type(_coconut_match_temp_13) is _Output and _coconut.len(_coconut_match_temp_13) == 3 else _coconut_match_data_fields(_coconut_match_temp_13, _Output, '_Output', 3)  #238 (line in Coconut source)
                        if (_coconut_match_temp_14 is not None) and (_coconut_match_temp_14[0] is None):  #238 (line in Coconut source)
                            _coconut_match_temp_15 = _coconut_match_temp_14[1]  #238 (line in Coconut source)
                            _coconut_match_temp_16 = _coconut_match_temp_14[2]  #238 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list) or _coconut.isinstance(_coconut_match_temp_15, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_15) == 1) and ((_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list) or _coconut.isinstance(_coconut_match_temp_16, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_16) == 0):  #238 (line in Coconut source)
                                _coconut_match_set_name_file = _coconut_match_temp_15[0]  #238 (line in Coconut source)
                                if not _coconut_match_kwargs:  #238 (line in Coconut source)
                                    _coconut_match_check_2 = True  #238 (line in Coconut source)
                if _coconut_match_check_2:  #238 (line in Coconut source)
                    file = _coconut_match_set_name_file  #238 (line in Coconut source)
                    if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_15, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_16, _coconut.str_like_types)):  #238 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _output_handle:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #238 (line in Coconut source)

                    return file  #238 (line in Coconut source)

        if not _coconut_match_check_2:  #239 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #239 (line in Coconut source)
                if _coconut_match_args_len == 1:  #239 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[0]  #239 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_17, _Output):  #239 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_temp_17 if _coconut_type(_coconut_match_temp_17) is _Output and _coconut.len(_coconut_match_temp_17) == 3 else _coconut_match_data_fields(_coconut_match_temp_17, _Output, '_Output', 3)  #239 (line in Coconut source)
                        if _coconut_match_temp_18 is not None:  #239 (line in Coconut source)
                            _coconut_match_set_name_echo = _coconut_match_temp_18[0]  #239 (line in Coconut source)
                            _coconut_match_temp_19 = _coconut_match_temp_18[1]  #239 (line in Coconut source)
                            _coconut_match_temp_20 = _coconut_match_temp_18[2]  #239 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_19, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_19, _coconut.list) or _coconut.isinstance(_coconut_match_temp_19, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_19) == 0) and ((_coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_20, _coconut.list) or _coconut.isinstance(_coconut_match_temp_20, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_20) == 0):  #239 (line in Coconut source)
                                if not _coconut_match_kwargs:  #239 (line in Coconut source)
                                    _coconut_match_check_2 = True  #239 (line in Coconut source)
                if _coconut_match_check_2:  #239 (line in Coconut source)
                    echo = _coconut_match_set_name_echo  #239 (line in Coconut source)
                    if echo is not None:  #239 (line in Coconut source)
                        if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_19, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_19, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_19, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_20, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_20, _coconut.str_like_types)):  #239 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _output_handle:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #239 (line in Coconut source)

                        return None  #239 (line in Coconut source)
                    else:  #239 (line in Coconut source)
                        _coconut_match_check_2 = False  #239 (line in Coconut source)

        if not _coconut_match_check_2:  #240 (line in Coconut source)
            if _coconut_match_args_len == 1:  #240 (line in Coconut source)
                if not _coconut_match_kwargs:  #240 (line in Coconut source)
                    _coconut_match_check_2 = True  #240 (line in Coconut source)
            if _coconut_match_check_2:  #240 (line in Coconut source)

                return _subprocess.PIPE  #240 (line in Coconut source)



        if _coconut_match_check_2 is False:  #234 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _output_handle:', _coconut_match_args, _coconut_match_kwargs)  #234 (line in Coconut source)




if TYPE_CHECKING:  #243 (line in Coconut source)
    @_coconut_tco  #243 (line in Coconut source)
    def _input_handle(opts: _coconut.typing.Sequence[CmdOption]) -> T.Any:  #243 (line in Coconut source)

        _coconut_case_fields_2 = _coconut_match_fields(None, FileStdin, 'FileStdin', 1)  # type: _coconut_matched_fields  #246 (line in Coconut source)
        if _coconut.isinstance(opts, _coconut.abc.Sequence) and not _coconut.isinstance(opts, (_coconut.str, _coconut.bytes)) and _coconut.len(opts) == 0:  #245 (line in Coconut source)
            return _subprocess.DEVNULL  #245 (line in Coconut source)
        if _coconut.isinstance(opts, _coconut.abc.Sequence) and not _coconut.isinstance(opts, (_coconut.str, _coconut.bytes)) and _coconut.len(opts) == 1 and _coconut.bool():  #246 (line in Coconut source)
            _coconut_case_item_0 = opts[0]  # pyright: ignore[reportGeneralTypeIssues]  #246 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, FileStdin)  #246 (line in Coconut source)
            path = _coconut.fields_of(FileStdin)(_coconut_case_item_0)[0]  #246 (line in Coconut source)
            return open(path, "rb")  #246 (line in Coconut source)
        if all((opt == InheritStdin() for opt in opts)):  #247 (line in Coconut source)
            return None  #247 (line in Coconut source)
        return _subprocess.PIPE  #248 (line in Coconut source)


else:  #243 (line in Coconut source)
    @_coconut_tco  #243 (line in Coconut source)
    @_coconut_match_params('0 opts', {"opts": '_coconut.typing.Sequence[CmdOption]', "return": 'T.Any'})  #244 (line in Coconut source)
    def _input_handle(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #243 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #243 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #243 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #243 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #243 (line in Coconut source)
        if not _coconut_match_check_3:  #245 (line in Coconut source)
            if _coconut_match_args_len == 1:  #245 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0]  #245 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list) or _coconut.isinstance(_coconut_match_temp_21, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_21) == 0):  #245 (line in Coconut source)
                    if not _coconut_match_kwargs:  #245 (line in Coconut source)
                        _coconut_match_check_3 = True  #245 (line in Coconut source)
            if _coconut_match_check_3:  #245 (line in Coconut source)
                if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_21, _coconut.str_like_types)):  #245 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _input_handle:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #245 (line in Coconut source)

                return _subprocess.DEVNULL  #245 (line in Coconut source)

        if not _coconut_match_check_3:  #246 (line in Coconut source)
            if _coconut_match_args_len == 1:  #246 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0]  #246 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_22, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_22, _coconut.list) or _coconut.isinstance(_coconut_match_temp_22, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_22) == 1):  #246 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_temp_22[0]  #246 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_23, FileStdin):  #246 (line in Coconut source)
                        _coconut_match_temp_24 = _coconut_match_fields(_coconut_match_temp_23, FileStdin, 'FileStdin', 1)  # type: _coconut_matched_fields  #246 (line in Coconut source)
                        if _coconut_match_temp_24 is not None:  #246 (line in Coconut source)
                            _coconut_match_set_name_path = _coconut_match_temp_24[0]  #246 (line in Coconut source)
                            if not _coconut_match_kwargs:  #246 (line in Coconut source)
                                _coconut_match_check_3 = True  #246 (line in Coconut source)
            if _coconut_match_check_3:  #246 (line in Coconut source)
                path = _coconut_match_set_name_path  #246 (line in Coconut source)
                if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_22, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_22, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_22, _coconut.str_like_types)):  #246 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _input_handle:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #246 (line in Coconut source)

                return _coconut_tail_call_of(open)(path, "rb")  #246 (line in Coconut source)

        if not _coconut_match_check_3:  #247 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #247 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("opts" in _coconut_match_kwargs)):  #247 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("opts")  #247 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_temp_25  #247 (line in Coconut source)
                if not _coconut_match_kwargs:  #247 (line in Coconut source)
                    _coconut_match_check_3 = True  #247 (line in Coconut source)
            if _coconut_match_check_3:  #247 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #247 (line in Coconut source)
                if all((opt == InheritStdin() for opt in opts)):  #247 (line in Coconut source)

                    return None  #247 (line in Coconut source)
                else:  #247 (line in Coconut source)
                    _coconut_match_check_3 = False  #247 (line in Coconut source)

        if not _coconut_match_check_3:  #248 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #248 (line in Coconut source)
            if _coconut_match_args_len == 1:  #248 (line in Coconut source)
                if not _coconut_match_kwargs:  #248 (line in Coconut source)
                    _coconut_match_check_3 = True  #248 (line in Coconut source)
            if _coconut_match_check_3:  #248 (line in Coconut source)

                return _subprocess.PIPE  #248 (line in Coconut source)



        if _coconut_match_check_3 is False:  #243 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _input_handle:', _coconut_match_args, _coconut_match_kwargs)  #243 (line in Coconut source)




if TYPE_CHECKING:  #251 (line in Coconut source)
    @_coconut_tco  #251 (line in Coconut source)
    def _input_bytes(opt: CmdOption) -> bytes:  #251 (line in Coconut source)

        _coconut_case_fields_3 = _coconut_match_fields(None, Stdin, 'Stdin', 1)  # type: _coconut_matched_fields  #253 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, StdinBS, 'StdinBS', 1)  # type: _coconut_matched_fields  #254 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, FileStdin, 'FileStdin', 1)  # type: _coconut_matched_fields  #255 (line in Coconut source)
        if _coconut.isinstance(opt, Stdin):  #253 (line in Coconut source)
            text = _coconut.fields_of(Stdin)(opt)[0]  #253 (line in Coconut source)
            return text.encode("utf-8", "surrogateescape")  #253 (line in Coconut source)
        if _coconut.isinstance(opt, StdinBS):  #254 (line in Coconut source)
            data_ = _coconut.fields_of(StdinBS)(opt)[0]  #254 (line in Coconut source)
            return data_  #254 (line in Coconut source)
        if _coconut.isinstance(opt, FileStdin):  #255 (line in Coconut source)
            path = _coconut.fields_of(FileStdin)(opt)[0]  #255 (line in Coconut source)
            with open(path, "rb") as file:  #256 (line in Coconut source)
                return file.read()  #257 (line in Coconut source)

            return None  #255 (line in Coconut source)
        return b""  #258 (line in Coconut source)


else:  #251 (line in Coconut source)
    @_coconut_tco  #251 (line in Coconut source)
    @_coconut_match_params('1 opt', {"opt": 'CmdOption', "return": 'bytes'})  #252 (line in Coconut source)
    def _input_bytes(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #251 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #251 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #251 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #251 (line in Coconut source)
        if not _coconut_match_check_4:  #253 (line in Coconut source)
            if _coconut_match_args_len == 1:  #253 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0]  #253 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_26, Stdin):  #253 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_fields(_coconut_match_temp_26, Stdin, 'Stdin', 1)  # type: _coconut_matched_fields  #253 (line in Coconut source)
                    if _coconut_match_temp_27 is not None:  #253 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_27[0]  #253 (line in Coconut source)
                        if not _coconut_match_kwargs:  #253 (line in Coconut source)
                            _coconut_match_check_4 = True  #253 (line in Coconut source)
            if _coconut_match_check_4:  #253 (line in Coconut source)
                text = _coconut_match_set_name_text  #253 (line in Coconut source)

                return _coconut_tail_call_of(text.encode)("utf-8", "surrogateescape")  #253 (line in Coconut source)

        if not _coconut_match_check_4:  #254 (line in Coconut source)
            if _coconut_match_args_len == 1:  #254 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0]  #254 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_28, StdinBS):  #254 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_fields(_coconut_match_temp_28, StdinBS, 'StdinBS', 1)  # type: _coconut_matched_fields  #254 (line in Coconut source)
                    if _coconut_match_temp_29 is not None:  #254 (line in Coconut source)
                        _coconut_match_set_name_data_ = _coconut_match_temp_29[0]  #254 (line in Coconut source)
                        if not _coconut_match_kwargs:  #254 (line in Coconut source)
                            _coconut_match_check_4 = True  #254 (line in Coconut source)
            if _coconut_match_check_4:  #254 (line in Coconut source)
                data_ = _coconut_match_set_name_data_  #254 (line in Coconut source)

                return data_  #254 (line in Coconut source)

        if not _coconut_match_check_4:  #255 (line in Coconut source)
            if _coconut_match_args_len == 1:  #255 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0]  #255 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_30, FileStdin):  #255 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_fields(_coconut_match_temp_30, FileStdin, 'FileStdin', 1)  # type: _coconut_matched_fields  #255 (line in Coconut source)
                    if _coconut_match_temp_31 is not None:  #255 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_31[0]  #255 (line in Coconut source)
                        if not _coconut_match_kwargs:  #255 (line in Coconut source)
                            _coconut_match_check_4 = True  #255 (line in Coconut source)
            if _coconut_match_check_4:  #255 (line in Coconut source)
                path = _coconut_match_set_name_path  #255 (line in Coconut source)

                with open(path, "rb") as file:  #256 (line in Coconut source)
                    return file.read()  #257 (line in Coconut source)

        if not _coconut_match_check_4:  #258 (line in Coconut source)
            if _coconut_match_args_len == 1:  #258 (line in Coconut source)
                if not _coconut_match_kwargs:  #258 (line in Coconut source)
                    _coconut_match_check_4 = True  #258 (line in Coconut source)
            if _coconut_match_check_4:  #258 (line in Coconut source)

                return b""  #258 (line in Coconut source)



        if _coconut_match_check_4 is False:  #251 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _input_bytes:', _coconut_match_args, _coconut_match_kwargs)  #251 (line in Coconut source)




class _Running(_coconut.typing.NamedTuple("_Running", [("popen", '_subprocess.Popen[bytes]'), ("pumps", 'T.List[_coconut.typing.Callable[[], None]]'), ("files", 'T.List[T.BinaryIO]'), ("start", 'float'), ("out", 'T.List[bytes]'), ("err", 'T.List[bytes]'), ("both", 'T.List[bytes]'), ("kept", 'T.List[bytes]')])):  #261 (line in Coconut source)
    """A command that's running."""  #274 (line in Coconut source)


    __slots__ = ()  #261 (line in Coconut source)
    _coconut_is_data = True  #261 (line in Coconut source)
    __match_args__ = ('popen', 'pumps', 'files', 'start', 'out', 'err', 'both', 'kept')  #261 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #261 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #261 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #261 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #261 (line in Coconut source)
    def __eq__(self, other):  #261 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #261 (line in Coconut source)
    def __hash__(self):  #261 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #261 (line in Coconut source)
    if not TYPE_CHECKING:  #261 (line in Coconut source)
        popen: _subprocess.Popen[bytes]  #261 (line in Coconut source)
        pumps: T.List[_coconut.typing.Callable[[], None]]  #261 (line in Coconut source)
        files: T.List[T.BinaryIO]  #261 (line in Coconut source)
        start: float  #261 (line in Coconut source)
        out: T.List[bytes]  #261 (line in Coconut source)
        err: T.List[bytes]  #261 (line in Coconut source)
        both: T.List[bytes]  #261 (line in Coconut source)
        kept: T.List[bytes]  #261 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #261 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #261 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #261 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #261 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #261 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (popen, pumps, files, start, out, err, both, kept,) = _coconut.data_field_getters(8)  #261 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #261 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('popen', 'pumps', 'files', 'start', 'out', 'err', 'both', 'kept'))  #261 (line in Coconut source)

def _pump(pipe: T.IO[bytes], sinks: T.List[_Sink]) -> None:  #277 (line in Coconut source)
    with pipe:  #278 (line in Coconut source)
        consume((sink(chunk) for chunk in iter((lambda: pipe.read(1 << 16)), b"") for sink in sinks))  #279 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pump)  #277 (line in Coconut source)


def _feed(pipe: T.IO[bytes], opts: _coconut.typing.Sequence[CmdOption]) -> None:  #282 (line in Coconut source)
    try:  #283 (line in Coconut source)
        with pipe:  #284 (line in Coconut source)
            consume(map(_coconut_base_compose(_input_bytes, (pipe.write, 0, False)), opts))  #285 (line in Coconut source)
    except BrokenPipeError:  #286 (line in Coconut source)
# (it didn't want all of its input)
        return  #288 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_feed)  #282 (line in Coconut source)


def _command_line(params: _Params) -> T.List[str]:  #291 (line in Coconut source)
    return ([_os.environ.get("COMSPEC", "cmd.exe"), "/d/q/c"] if _os.name == "nt" else ["/bin/sh", "-c"]) + [  #292 (line in Coconut source)
        " ".join(params.command),  #293 (line in Coconut source)
        ] if Shell() in params.opts else params.command  #294 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_command_line)  #291 (line in Coconut source)


_output_results = {"Stdout", "StdoutTrim", "StdoutBS"}  #297 (line in Coconut source)
_error_results = {"Stderr", "StderrBS"}  #298 (line in Coconut source)
_both_results = {"Stdouterr", "StdouterrBS"}  #299 (line in Coconut source)


def _start(params: _Params) -> _Running:  #302 (line in Coconut source)
    opts = params.opts  #303 (line in Coconut source)
    wanted = {result.name for result in params.results}  #304 (line in Coconut source)
    in_background = "Process" in wanted  #305 (line in Coconut source)
    inputs = [opt for opt in opts if (isinstance)(opt, (Stdin, StdinBS, FileStdin, InheritStdin))]  #306 (line in Coconut source)
    out_paths = [opt.path for opt in opts if (isinstance)(opt, FileStdout)]  #307 (line in Coconut source)
    err_paths = [opt.path for opt in opts if (isinstance)(opt, FileStderr)]  #308 (line in Coconut source)
    files = {path: open(path, "wb", buffering=0) for path in dict.fromkeys(out_paths + err_paths)}  #309 (line in Coconut source)
    out: T.List[bytes] = []  #310 (line in Coconut source)
    err: T.List[bytes] = []  #311 (line in Coconut source)
    both: T.List[bytes] = []  #312 (line in Coconut source)
    kept: T.List[bytes] = []  #313 (line in Coconut source)

    def output(own: T.Set[str], stream: T.TextIO, paths: T.List[str], echo: type, keep: bool, buffer: T.List[bytes]):  #315 (line in Coconut source)
        return _Output(  #315 (line in Coconut source)
            stream if _last(echo, opts, not (own | _both_results) & wanted and not paths) else None,  #316 (line in Coconut source)
            tuple((files[path] for path in dict.fromkeys(paths))),  #317 (line in Coconut source)
            (*([buffer,] if own & wanted else []), *([both,] if _both_results & wanted else []), *([kept,] if keep else [])))  #318 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(output, None, lambda: {"T": lambda: T, "str": lambda: str, "type": lambda: type, "bool": lambda: bool, "bytes": lambda: bytes})  #315 (line in Coconut source)


    out_to = output(  #321 (line in Coconut source)
        _output_results, _sys.stdout, out_paths, EchoStdout, _last(WithStdout, opts, False) and not in_background, out)  #322 (line in Coconut source)
    err_to = output(  #324 (line in Coconut source)
        _error_results, _sys.stderr, err_paths, EchoStderr, _last(WithStderr, opts, True) and not in_background, err)  #325 (line in Coconut source)
    directories = [opt.directory for opt in opts if (isinstance)(opt, Cwd)]  #327 (line in Coconut source)
    popen: _subprocess.Popen[bytes] = T.cast(T.Any, _subprocess.Popen)(  #328 (line in Coconut source)
        _command_line(params),  #329 (line in Coconut source)
        cwd=_os.path.join(*directories) if directories else None,  #330 (line in Coconut source)
        env=_environment(opts),  #331 (line in Coconut source)
        stdin=_input_handle(inputs),  #332 (line in Coconut source)
        stdout=_output_handle(out_to),  #333 (line in Coconut source)
        stderr=_output_handle(err_to),  #334 (line in Coconut source)
        bufsize=0,  #335 (line in Coconut source)
        close_fds=CloseFileHandles() in opts,  #336 (line in Coconut source)
        **(_new_group() if NoProcessGroup() not in opts else {}))  #337 (line in Coconut source)
    return _Running(  #339 (line in Coconut source)
        popen, [  #340 (line in Coconut source)
            *([lambda: _feed(T.cast(T.Any, popen.stdin), inputs),] if popen.stdin is not None else []),  #342 (line in Coconut source)
            *([lambda: _pump(T.cast(T.Any, popen.stdout), out_to.sinks()),] if popen.stdout is not None else []),  #343 (line in Coconut source)
            *([lambda: _pump(T.cast(T.Any, popen.stderr), err_to.sinks()),] if popen.stderr is not None else [])],  #344 (line in Coconut source)
        list(files.values()),  #346 (line in Coconut source)
        _time.monotonic(),  #347 (line in Coconut source)
        out,  #348 (line in Coconut source)
        err,  #349 (line in Coconut source)
        both,  #350 (line in Coconut source)
        kept)  #351 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_start)  #302 (line in Coconut source)


def _signal_group(popen: _subprocess.Popen[bytes], sig: int) -> None:  #355 (line in Coconut source)
    try:  #356 (line in Coconut source)
        _os.killpg(popen.pid, sig)  #357 (line in Coconut source)
    except (ProcessLookupError, PermissionError):  #358 (line in Coconut source)
# (they have all ended)
        return  #360 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_signal_group)  #355 (line in Coconut source)


def _ends_within(popen: _subprocess.Popen[bytes], seconds: float) -> bool:  #363 (line in Coconut source)
    try:  #364 (line in Coconut source)
        popen.wait(seconds)  #365 (line in Coconut source)
        return True  #366 (line in Coconut source)
    except _subprocess.TimeoutExpired:  #367 (line in Coconut source)
        return False  #368 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ends_within)  #363 (line in Coconut source)


def _abort(params: _Params, popen: _subprocess.Popen[bytes]) -> (_coconut.typing.Tuple[()]):  #371 (line in Coconut source)
    """Stops a command, and what it started, which get some time to end by themselves."""  #372 (line in Coconut source)
    in_group = _os.name != "nt" and NoProcessGroup() not in params.opts  #373 (line in Coconut source)
    if in_group:  #374 (line in Coconut source)
        _signal_group(popen, _signal.SIGINT)  #375 (line in Coconut source)
    if not (in_group and _ends_within(popen, 3)):  #376 (line in Coconut source)
        popen.terminate()  #377 (line in Coconut source)
    if not _ends_within(popen, 3):  #378 (line in Coconut source)
        popen.kill()  #379 (line in Coconut source)
    if in_group:  #380 (line in Coconut source)
        _signal_group(popen, _signal.SIGKILL)  #381 (line in Coconut source)
    return ()  #382 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_abort)  #371 (line in Coconut source)


def _close_all(files: T.List[T.BinaryIO]) -> (_coconut.typing.Tuple[()]):  #385 (line in Coconut source)
    return (lambda _: ())(consume(map(((lambda _coconut_obj: _coconut_obj.close()) if TYPE_CHECKING else _coconut.operator.methodcaller("close")), files)))  #385 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_close_all)  #385 (line in Coconut source)


@_coconut_tco  #388 (line in Coconut source)
def _run_command(params: _Params) -> IO[_Finished]:  #388 (line in Coconut source)
    return _coconut_tail_call_of(mask(lambda restore: IO(lambda: _start(params)).__bind__(  #389 (line in Coconut source)
        lambda running: (onException)(restore(_go_on(params, running)), IO(lambda: _abort(params, running.popen)))  #390 (line in Coconut source)
        )).__bind__)(lambda finished: _check(params, finished[0], finished[1]))  #391 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_command)  #388 (line in Coconut source)


@do  #394 (line in Coconut source)
async def _go_on(params: _Params, running: _Running) -> IO[(_coconut.typing.Tuple[_Finished, T.List[bytes]])]:  #395 (line in Coconut source)
    pumps = await mapM((lambda pump: async_(IO(pump))), running.pumps)  #396 (line in Coconut source)
    done = (finally_)(mapM_(wait, pumps), IO(lambda: _close_all(running.files)))  #397 (line in Coconut source)
    if Process in params.results:  #398 (line in Coconut source)
        await async_(done)  #399 (line in Coconut source)
        return pure((_finished(params, running, ExitSuccess()), []))  #400 (line in Coconut source)
# (a thread that waits for a process can't be interrupted, but this one can)
    process = await async_(IO(running.popen.wait))  #402 (line in Coconut source)
    seconds = _last(Timeout, params.opts, None)  #403 (line in Coconut source)
    stop = pure(()) if seconds is None else (seqM)(sleep(seconds), IO(lambda: _abort(params, running.popen)))  #404 (line in Coconut source)
    code = await withAsync(stop, lambda _: (seqM)(done, wait(process)))  #405 (line in Coconut source)
    return pure((_finished(params, running, ExitFailure(code) if code else ExitSuccess()), running.kept))  #406 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_go_on)  #394 (line in Coconut source)


def _finished(params: _Params, running: _Running, code: ExitCode) -> _Finished:  #409 (line in Coconut source)
    return _Finished(  #409 (line in Coconut source)
        running.popen,  #410 (line in Coconut source)
        code,  #411 (line in Coconut source)
        b"".join(running.out),  #412 (line in Coconut source)
        b"".join(running.err),  #413 (line in Coconut source)
        b"".join(running.both),  #414 (line in Coconut source)
        _time.monotonic() - running.start,  #415 (line in Coconut source)
        _last(UserCommand, params.opts, _shown_command(params.command)),  #416 (line in Coconut source)
        BinaryPipes() in params.opts)  #417 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_finished)  #409 (line in Coconut source)


@_coconut_tco  #421 (line in Coconut source)
def _check(params: _Params, finished: _Finished, kept: T.List[bytes]) -> IO[_Finished]:  #421 (line in Coconut source)
    if finished.code == ExitSuccess() or Exit in params.results:  #423 (line in Coconut source)
        return _coconut_tail_call_of(pure)(finished)  #423 (line in Coconut source)
    return _coconut_tail_call_of(throwIO)(OSError(_failure(params, finished, kept)))  #424 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check)  #421 (line in Coconut source)


def _failure(params: _Params, finished: _Finished, kept: T.List[bytes]) -> str:  #428 (line in Coconut source)
    actual = _shown_command(_command_line(params))  #429 (line in Coconut source)
    directories = [opt.directory for opt in params.opts if (isinstance)(opt, Cwd)]  #430 (line in Coconut source)
    captured = (  #431 (line in Coconut source)
        (["Stderr",] if _last(WithStderr, params.opts, True) else [])  #432 (line in Coconut source)
        + (["Stdout",] if _last(WithStdout, params.opts, False) else []))  #433 (line in Coconut source)
    text = b"".join(kept).decode("utf-8", "replace").lstrip("\n")  #435 (line in Coconut source)
    return "\n".join([  #436 (line in Coconut source)
        f"Development.Shake.{params.name}, system command failed",  #437 (line in Coconut source)
        f"Command line: {actual}",  #438 (line in Coconut source)
        *([f"Original command line: {finished.line}",] if finished.line != actual else []),  #439 (line in Coconut source)
        *([f"Current directory: {_os.path.realpath(_os.path.join(*directories))}",] if directories else []),  #440 (line in Coconut source)
        f"Exit code: {T.cast(T.Any, finished.code).code}",  #441 (line in Coconut source)
        "Stderr not captured because WithStderr False was used" if not captured  #442 (line in Coconut source)
        else f"{' and '.join(captured)} {('was' if len(captured) == 1 else 'were')} empty" if not text  #443 (line in Coconut source)
        else f"{' and '.join(captured)}:\n{text}"])  #444 (line in Coconut source)


# What's exported:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_failure)  #428 (line in Coconut source)


if TYPE_CHECKING:  #451 (line in Coconut source)
    _coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #451 (line in Coconut source)
    _coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #451 (line in Coconut source)
    _coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #451 (line in Coconut source)
    _coconut_typevar_D_0 = _coconut.typing.TypeVar("_coconut_typevar_D_0", infer_variance=True)  #451 (line in Coconut source)
    @_coconut.typing.overload  #451 (line in Coconut source)
    @_coconut_tco  #451 (line in Coconut source)
    def cmd(results: CmdResult[_coconut_typevar_A_1], *args: T.Any) -> Action[_coconut_typevar_A_1]:  #451 (line in Coconut source)
        """
    cmd :: CmdArguments args => args :-> Action r
    -- runs a command, and gives what its first argument asks for: something
    --  like Stdout or Exit, or a tuple of them. The other arguments are
    --  strings, which are split into words; lists of strings, which aren't;
    --  CmdOptions; and Maybes of any of those.
    """  #451 (line in Coconut source)

        return (fmap)(_coconut_partial(_results_of, results), _run_action(_params("cmd", results, args)))  #465 (line in Coconut source)


    @_coconut.typing.overload  #451 (line in Coconut source)
    @_coconut_tco  #451 (line in Coconut source)
    def cmd(results: (_coconut.typing.Tuple[CmdResult[_coconut_typevar_A_1], CmdResult[_coconut_typevar_B_0]]), *args: T.Any) -> Action[(_coconut.typing.Tuple[_coconut_typevar_A_1, _coconut_typevar_B_0])]:  #451 (line in Coconut source)
        """
    cmd :: CmdArguments args => args :-> Action r
    -- runs a command, and gives what its first argument asks for: something
    --  like Stdout or Exit, or a tuple of them. The other arguments are
    --  strings, which are split into words; lists of strings, which aren't;
    --  CmdOptions; and Maybes of any of those.
    """  #451 (line in Coconut source)

        return (fmap)(_coconut_partial(_results_of, results), _run_action(_params("cmd", results, args)))  #465 (line in Coconut source)


    @_coconut.typing.overload  #451 (line in Coconut source)
    @_coconut_tco  #451 (line in Coconut source)
    def cmd(results: (_coconut.typing.Tuple[CmdResult[_coconut_typevar_A_1], CmdResult[_coconut_typevar_B_0], CmdResult[_coconut_typevar_C_0]]), *args: T.Any) -> Action[(_coconut.typing.Tuple[_coconut_typevar_A_1, _coconut_typevar_B_0, _coconut_typevar_C_0])]:  #451 (line in Coconut source)
        """
    cmd :: CmdArguments args => args :-> Action r
    -- runs a command, and gives what its first argument asks for: something
    --  like Stdout or Exit, or a tuple of them. The other arguments are
    --  strings, which are split into words; lists of strings, which aren't;
    --  CmdOptions; and Maybes of any of those.
    """  #451 (line in Coconut source)

        return (fmap)(_coconut_partial(_results_of, results), _run_action(_params("cmd", results, args)))  #465 (line in Coconut source)


    @_coconut.typing.overload  #451 (line in Coconut source)
    @_coconut_tco  #451 (line in Coconut source)
    def cmd(results: (_coconut.typing.Tuple[CmdResult[_coconut_typevar_A_1], CmdResult[_coconut_typevar_B_0], CmdResult[_coconut_typevar_C_0], CmdResult[_coconut_typevar_D_0]]), *args: T.Any) -> Action[(_coconut.typing.Tuple[_coconut_typevar_A_1, _coconut_typevar_B_0, _coconut_typevar_C_0, _coconut_typevar_D_0])]:  #451 (line in Coconut source)
        """
    cmd :: CmdArguments args => args :-> Action r
    -- runs a command, and gives what its first argument asks for: something
    --  like Stdout or Exit, or a tuple of them. The other arguments are
    --  strings, which are split into words; lists of strings, which aren't;
    --  CmdOptions; and Maybes of any of those.
    """  #451 (line in Coconut source)

        return (fmap)(_coconut_partial(_results_of, results), _run_action(_params("cmd", results, args)))  #465 (line in Coconut source)


    @_coconut_tco  #451 (line in Coconut source)
    def cmd(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #451 (line in Coconut source)
        """
    cmd :: CmdArguments args => args :-> Action r
    -- runs a command, and gives what its first argument asks for: something
    --  like Stdout or Exit, or a tuple of them. The other arguments are
    --  strings, which are split into words; lists of strings, which aren't;
    --  CmdOptions; and Maybes of any of those.
    """  #451 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #451 (line in Coconut source)
else:  #451 (line in Coconut source)
    @_coconut_tco  #451 (line in Coconut source)
    @_coconut_match_params('0 results, *args')  #458 (line in Coconut source)
    def cmd(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #451 (line in Coconut source)
        """
    cmd :: CmdArguments args => args :-> Action r
    -- runs a command, and gives what its first argument asks for: something
    --  like Stdout or Exit, or a tuple of them. The other arguments are
    --  strings, which are split into words; lists of strings, which aren't;
    --  CmdOptions; and Maybes of any of those.
    """  #451 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #451 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #451 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #451 (line in Coconut source)
        if not _coconut_match_check_5:  #465 (line in Coconut source)
            if _coconut_match_args_len >= 1 and not _coconut_match_kwargs or ((_coconut_match_args_len > 0) != ("results" in _coconut_match_kwargs)):  #465 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1:]  #465 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("results")  #465 (line in Coconut source)
                _coconut_match_set_name_results = _coconut_match_temp_32  #465 (line in Coconut source)
                if not _coconut_match_kwargs:  #465 (line in Coconut source)
                    _coconut_match_check_5 = True  #465 (line in Coconut source)
            if _coconut_match_check_5:  #465 (line in Coconut source)
                results = _coconut_match_set_name_results  #465 (line in Coconut source)
                args = _coconut_match_set_name_args  #465 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(_coconut_partial(_results_of, results), _run_action(_params("cmd", results, args)))  #465 (line in Coconut source)



        if _coconut_match_check_5 is False:  #451 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def cmd[A, B, C, D]:', _coconut_match_args, _coconut_match_kwargs)  #451 (line in Coconut source)




@_coconut_tco  #468 (line in Coconut source)
def cmd_(*args: T.Any) -> Action[Unit]:  #468 (line in Coconut source)
    """
    cmd_ :: CmdArguments args => args :-> Action ()
    -- runs a command, whose failure is an error
    """  #472 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda _: (), _run_action(_params("cmd_", (), args)))  #473 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cmd_)  #468 (line in Coconut source)


if TYPE_CHECKING:  #476 (line in Coconut source)
    _coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #476 (line in Coconut source)
    _coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #476 (line in Coconut source)
    _coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #476 (line in Coconut source)
    _coconut_typevar_D_1 = _coconut.typing.TypeVar("_coconut_typevar_D_1", infer_variance=True)  #476 (line in Coconut source)
    @_coconut.typing.overload  #476 (line in Coconut source)
    @_coconut_tco  #476 (line in Coconut source)
    def cmdIO(results: CmdResult[_coconut_typevar_A_2], *args: T.Any) -> IO[_coconut_typevar_A_2]:  #476 (line in Coconut source)
        """
    cmd :: CmdArguments args => args :-> IO r
    -- cmd in IO, for outside of a build
    """  #476 (line in Coconut source)

        return (fmap)(_coconut_partial(_results_of, results), _run_command(_params("cmd", results, args)))  #487 (line in Coconut source)


    @_coconut.typing.overload  #476 (line in Coconut source)
    @_coconut_tco  #476 (line in Coconut source)
    def cmdIO(results: (_coconut.typing.Tuple[CmdResult[_coconut_typevar_A_2], CmdResult[_coconut_typevar_B_1]]), *args: T.Any) -> IO[(_coconut.typing.Tuple[_coconut_typevar_A_2, _coconut_typevar_B_1])]:  #476 (line in Coconut source)
        """
    cmd :: CmdArguments args => args :-> IO r
    -- cmd in IO, for outside of a build
    """  #476 (line in Coconut source)

        return (fmap)(_coconut_partial(_results_of, results), _run_command(_params("cmd", results, args)))  #487 (line in Coconut source)


    @_coconut.typing.overload  #476 (line in Coconut source)
    @_coconut_tco  #476 (line in Coconut source)
    def cmdIO(results: (_coconut.typing.Tuple[CmdResult[_coconut_typevar_A_2], CmdResult[_coconut_typevar_B_1], CmdResult[_coconut_typevar_C_1]]), *args: T.Any) -> IO[(_coconut.typing.Tuple[_coconut_typevar_A_2, _coconut_typevar_B_1, _coconut_typevar_C_1])]:  #476 (line in Coconut source)
        """
    cmd :: CmdArguments args => args :-> IO r
    -- cmd in IO, for outside of a build
    """  #476 (line in Coconut source)

        return (fmap)(_coconut_partial(_results_of, results), _run_command(_params("cmd", results, args)))  #487 (line in Coconut source)


    @_coconut.typing.overload  #476 (line in Coconut source)
    @_coconut_tco  #476 (line in Coconut source)
    def cmdIO(results: (_coconut.typing.Tuple[CmdResult[_coconut_typevar_A_2], CmdResult[_coconut_typevar_B_1], CmdResult[_coconut_typevar_C_1], CmdResult[_coconut_typevar_D_1]]), *args: T.Any) -> IO[(_coconut.typing.Tuple[_coconut_typevar_A_2, _coconut_typevar_B_1, _coconut_typevar_C_1, _coconut_typevar_D_1])]:  #476 (line in Coconut source)
        """
    cmd :: CmdArguments args => args :-> IO r
    -- cmd in IO, for outside of a build
    """  #476 (line in Coconut source)

        return (fmap)(_coconut_partial(_results_of, results), _run_command(_params("cmd", results, args)))  #487 (line in Coconut source)


    @_coconut_tco  #476 (line in Coconut source)
    def cmdIO(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #476 (line in Coconut source)
        """
    cmd :: CmdArguments args => args :-> IO r
    -- cmd in IO, for outside of a build
    """  #476 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #476 (line in Coconut source)
else:  #476 (line in Coconut source)
    @_coconut_tco  #476 (line in Coconut source)
    @_coconut_match_params('0 results, *args')  #480 (line in Coconut source)
    def cmdIO(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #476 (line in Coconut source)
        """
    cmd :: CmdArguments args => args :-> IO r
    -- cmd in IO, for outside of a build
    """  #476 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #476 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #476 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #476 (line in Coconut source)
        if not _coconut_match_check_6:  #487 (line in Coconut source)
            if _coconut_match_args_len >= 1 and not _coconut_match_kwargs or ((_coconut_match_args_len > 0) != ("results" in _coconut_match_kwargs)):  #487 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1:]  #487 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("results")  #487 (line in Coconut source)
                _coconut_match_set_name_results = _coconut_match_temp_33  #487 (line in Coconut source)
                if not _coconut_match_kwargs:  #487 (line in Coconut source)
                    _coconut_match_check_6 = True  #487 (line in Coconut source)
            if _coconut_match_check_6:  #487 (line in Coconut source)
                results = _coconut_match_set_name_results  #487 (line in Coconut source)
                args = _coconut_match_set_name_args  #487 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(_coconut_partial(_results_of, results), _run_command(_params("cmd", results, args)))  #487 (line in Coconut source)



        if _coconut_match_check_6 is False:  #476 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def cmdIO[A, B, C, D]:', _coconut_match_args, _coconut_match_kwargs)  #476 (line in Coconut source)




@_coconut_tco  #490 (line in Coconut source)
def cmdIO_(*args: T.Any) -> IO[Unit]:  #490 (line in Coconut source)
    """
    cmd_ :: CmdArguments args => args :-> IO ()
    """  #493 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda _: (), _run_command(_params("cmd_", (), args)))  #494 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cmdIO_)  #490 (line in Coconut source)


@_coconut_tco  #497 (line in Coconut source)
def command(results: T.Any, opts: _coconut.typing.Sequence[CmdOption], program: str, args: _coconut.typing.Sequence[str]) -> Action[T.Any]:  #497 (line in Coconut source)
    """
    command :: CmdResult r => [CmdOption] -> String -> [String] -> Action r
    -- cmd, with a program and its arguments, which aren't split
    """  #501 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(  #502 (line in Coconut source)
        _coconut_partial(_results_of, results),  #503 (line in Coconut source)
        _run_action(_Params("command", _as_results(results), tuple(opts), [program, *args])))  #502 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(command)  #497 (line in Coconut source)


@_coconut_tco  #507 (line in Coconut source)
def command_(opts: _coconut.typing.Sequence[CmdOption], program: str, args: _coconut.typing.Sequence[str]) -> Action[Unit]:  #507 (line in Coconut source)
    """
    command_ :: [CmdOption] -> String -> [String] -> Action ()
    """  #510 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda _: (), _run_action(_Params("command_", (), tuple(opts), [program, *args])))  #511 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(command_)  #507 (line in Coconut source)


@_coconut_tco  #514 (line in Coconut source)
def addPath(before: _coconut.typing.Sequence[str], after: _coconut.typing.Sequence[str]) -> IO[CmdOption]:  #514 (line in Coconut source)
    """
    addPath :: MonadIO m => [String] -> [String] -> m CmdOption
    -- the environment as it is now, with more directories in PATH
    """  #518 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: Env(list(T.cast(T.Dict[str, str], _environment((AddPath(before, after),))).items())))  #519 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addPath)  #514 (line in Coconut source)


@_coconut_tco  #522 (line in Coconut source)
def addEnv(variables: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]) -> IO[CmdOption]:  #522 (line in Coconut source)
    """
    addEnv :: MonadIO m => [(String, String)] -> m CmdOption
    -- the environment as it is now, with more variables
    """  #526 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: Env(list((dict(_os.environ) | dict(variables)).items())))  #527 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addEnv)  #522 (line in Coconut source)


__all__ = [  #530 (line in Coconut source)
    "CmdResult",  #531 (line in Coconut source)
    "Exit",  #532 (line in Coconut source)
    "Stdout",  #533 (line in Coconut source)
    "StdoutTrim",  #534 (line in Coconut source)
    "Stderr",  #535 (line in Coconut source)
    "Stdouterr",  #536 (line in Coconut source)
    "StdoutBS",  #537 (line in Coconut source)
    "StderrBS",  #538 (line in Coconut source)
    "StdouterrBS",  #539 (line in Coconut source)
    "CmdTime",  #540 (line in Coconut source)
    "CmdLine",  #541 (line in Coconut source)
    "Process",  #542 (line in Coconut source)
    "cmd",  #543 (line in Coconut source)
    "cmd_",  #544 (line in Coconut source)
    "cmdIO",  #545 (line in Coconut source)
    "cmdIO_",  #546 (line in Coconut source)
    "command",  #547 (line in Coconut source)
    "command_",  #548 (line in Coconut source)
    "addPath",  #549 (line in Coconut source)
    "addEnv"]  #550 (line in Coconut source)
