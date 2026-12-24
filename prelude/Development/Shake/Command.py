#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x261d3455

# Compiled with Coconut version 3.4.0-post_dev44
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
    _coconut_header_info = ('3.4.0-post_dev44', '39', True)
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
    """What to run, and what for."""  #138 (line in Coconut source)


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

if TYPE_CHECKING:  #141 (line in Coconut source)
    @_coconut_tco  #141 (line in Coconut source)
    def _argument(arg: T.Any) -> T.List[Either[CmdOption, str]]:  #141 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #144 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #145 (line in Coconut source)
        if _coconut.isinstance(arg, str):  #143 (line in Coconut source)
            _coconut_case_arg_0 = arg  #143 (line in Coconut source)
            return list(map(Right, _coconut_case_arg_0.split()))  #143 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #144 (line in Coconut source)
        if _coconut.is_instance(arg, _coconut_case_instance_0):  #144 (line in Coconut source)
            return []  #144 (line in Coconut source)
        if _coconut.isinstance(arg, Just):  #145 (line in Coconut source)
            _coconut_case_arg_1 = _coconut.fields_of(Just)(arg)[0]  #145 (line in Coconut source)
            return _argument(_coconut_case_arg_1)  #145 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(CmdOption, _coconut.typing.cast(CmdOption, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #146 (line in Coconut source)
        if _coconut.is_instance(arg, _coconut_case_instance_1):  #146 (line in Coconut source)
            _coconut_case_arg_2 = arg  #146 (line in Coconut source)
            return [Left(_coconut_case_arg_2),]  #146 (line in Coconut source)
        args = arg  #147 (line in Coconut source)
        return [  #147 (line in Coconut source)
            Left(arg) if (isinstance)(arg, CmdOption) else Right(arg) for arg in args]  #148 (line in Coconut source)


else:  #141 (line in Coconut source)
    @_coconut_tco  #141 (line in Coconut source)
    @_coconut_match_params('0 arg', {"arg": 'T.Any', "return": 'T.List[Either[CmdOption, str]]'})  #141 (line in Coconut source)
    def _argument(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #141 (line in Coconut source)

        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #141 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #141 (line in Coconut source)
        while True:  #141 (line in Coconut source)
            _coconut_match_check_0 = False  # type: _coconut.bool  #141 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #141 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #141 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #141 (line in Coconut source)
            if not _coconut_match_check_0:  #143 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #143 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("arg" in _coconut_match_kwargs)):  #143 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("arg")  #143 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_0, str):  #143 (line in Coconut source)
                        _coconut_match_set_name_arg = _coconut_match_temp_0  #143 (line in Coconut source)
                        if not _coconut_match_kwargs:  #143 (line in Coconut source)
                            _coconut_match_check_0 = True  #143 (line in Coconut source)
                if _coconut_match_check_0:  #143 (line in Coconut source)
                    arg = _coconut_match_set_name_arg  #143 (line in Coconut source)

                    return list(map(Right, arg.split()))  #143 (line in Coconut source)

            if not _coconut_match_check_0:  #144 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #144 (line in Coconut source)
                if _coconut_match_args_len == 1:  #144 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[0]  #144 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_1, Nothing):  #144 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_1, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #144 (line in Coconut source)
                        if _coconut_match_temp_2 is not None:  #144 (line in Coconut source)
                            if not _coconut_match_kwargs:  #144 (line in Coconut source)
                                _coconut_match_check_0 = True  #144 (line in Coconut source)
                if _coconut_match_check_0:  #144 (line in Coconut source)

                    return []  #144 (line in Coconut source)

            if not _coconut_match_check_0:  #145 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #145 (line in Coconut source)
                if _coconut_match_args_len == 1:  #145 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0]  #145 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_3, Just):  #145 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_3, Just, 'Just', 1)  # type: _coconut_matched_fields  #145 (line in Coconut source)
                        if _coconut_match_temp_4 is not None:  #145 (line in Coconut source)
                            _coconut_match_set_name_arg = _coconut_match_temp_4[0]  #145 (line in Coconut source)
                            if not _coconut_match_kwargs:  #145 (line in Coconut source)
                                _coconut_match_check_0 = True  #145 (line in Coconut source)
                if _coconut_match_check_0:  #145 (line in Coconut source)
                    arg = _coconut_match_set_name_arg  #145 (line in Coconut source)

                    try:  #145 (line in Coconut source)
                        _coconut_tre_check_0 = _argument is _coconut_recursive_func_0  #145 (line in Coconut source)
                    except _coconut.NameError:  #145 (line in Coconut source)
                        _coconut_tre_check_0 = False  #145 (line in Coconut source)
                    if _coconut_tre_check_0:  #145 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(arg)  #145 (line in Coconut source)
                        continue  #145 (line in Coconut source)
                    else:  #145 (line in Coconut source)
                        return _coconut_tail_call_of(_argument)(arg)  #145 (line in Coconut source)


            if not _coconut_match_check_0:  #146 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #146 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("arg" in _coconut_match_kwargs)):  #146 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("arg")  #146 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_5, CmdOption):  #146 (line in Coconut source)
                        _coconut_match_set_name_arg = _coconut_match_temp_5  #146 (line in Coconut source)
                        if not _coconut_match_kwargs:  #146 (line in Coconut source)
                            _coconut_match_check_0 = True  #146 (line in Coconut source)
                if _coconut_match_check_0:  #146 (line in Coconut source)
                    arg = _coconut_match_set_name_arg  #146 (line in Coconut source)

                    return [Left(arg),]  #146 (line in Coconut source)

            if not _coconut_match_check_0:  #147 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #147 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("args" in _coconut_match_kwargs)):  #147 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("args")  #147 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_6  #147 (line in Coconut source)
                    if not _coconut_match_kwargs:  #147 (line in Coconut source)
                        _coconut_match_check_0 = True  #147 (line in Coconut source)
                if _coconut_match_check_0:  #147 (line in Coconut source)
                    args = _coconut_match_set_name_args  #147 (line in Coconut source)

                    return [Left(arg) if (isinstance)(arg, CmdOption) else Right(arg) for arg in args]  #148 (line in Coconut source)



            if _coconut_match_check_0 is False:  #141 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _argument', _coconut_match_args, _coconut_match_kwargs)  #141 (line in Coconut source)
            return None  #141 (line in Coconut source)

    _coconut_recursive_func_0 = _argument  #141 (line in Coconut source)



def _params(name: str, results: T.Any, args: T.Tuple[T.Any, ...]) -> _Params:  #152 (line in Coconut source)
    opts, command_line = partitionEithers(flatten(map(_argument, args)))  #153 (line in Coconut source)
    if not command_line:  #154 (line in Coconut source)
        raise error("Error, no executable or arguments given to Development.Shake.cmd")  #155 (line in Coconut source)
    return _Params(name, _as_results(results), tuple(opts), list(command_line))  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_params)  #152 (line in Coconut source)


def _as_results(results: T.Any) -> T.Tuple[CmdResult[T.Any], ...]:  #159 (line in Coconut source)
    return (results,) if (isinstance)(results, CmdResult) else tuple(results)  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_as_results)  #159 (line in Coconut source)


@_coconut_tco  #163 (line in Coconut source)
def _results_of(results: T.Any, finished: _Finished) -> T.Any:  #163 (line in Coconut source)
    if (isinstance)(results, CmdResult):  #166 (line in Coconut source)
        return _coconut_tail_call_of(results.get)(finished)  #165 (line in Coconut source)
    return tuple((result.get(finished) for result in results))  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_results_of)  #163 (line in Coconut source)


def _shown_command(args: T.List[str]) -> str:  #171 (line in Coconut source)
    return " ".join(  #172 (line in Coconut source)
        (arg  #173 (line in Coconut source)
        if arg and not _re.search(r"[\s\"']" if _os.name == "nt" else r"[\s\"'\\]", arg)  #174 (line in Coconut source)
        else showCommandForUser(arg, [])  #175 (line in Coconut source)
        for arg in args))  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shown_command)  #171 (line in Coconut source)


def _last(tp: type, opts: _coconut.typing.Iterable[CmdOption], default: T.Any) -> T.Any:  #180 (line in Coconut source)
    """What's in the last option of a type."""  #181 (line in Coconut source)
    return (  #182 (line in Coconut source)
        (lambda found: found[-1] if found else default)(  #184 (line in Coconut source)
        [T.cast(T.Any, opt)[0] for opt in opts if (isinstance)(opt, tp)]))  #183 (line in Coconut source)


# In an action:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_last)  #180 (line in Coconut source)


@_coconut_tco  #191 (line in Coconut source)
def _run_action(params: _Params) -> Action[_coconut.typing.Optional[_Finished]]:  #191 (line in Coconut source)
    return _coconut_tail_call_of((bind))(getShakeOptions, (lambda opts: (bind)(getVerbosity, _coconut_partial(_run_with,  #192 (line in Coconut source)
        opts, params._replace(opts=(*opts.shakeCommandOptions, *params.opts))))))  #193 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_action)  #191 (line in Coconut source)


if TYPE_CHECKING:  #197 (line in Coconut source)
    @_coconut_tco  #197 (line in Coconut source)
    def _run_with(opts: ShakeOptions, params: _Params, verbosity: Verbosity) -> Action[_coconut.typing.Optional[_Finished]]:  #197 (line in Coconut source)

        if not params.results and not opts.shakeRunCommands:  #202 (line in Coconut source)
            return pure(None)  #203 (line in Coconut source)
        _coconut_where_cwd_0 = _last(Cwd, params.opts, None)  #213 (line in Coconut source)
        _coconut_where_directory_0 = "" if _coconut_where_cwd_0 is None else f"cd {_coconut_where_cwd_0}; "  #214 (line in Coconut source)
        _coconut_where_name_0 = _last(Traced, params.opts, takeBaseName(  #215 (line in Coconut source)
            params.command[0].split()[0] if Shell() in params.opts else params.command[0]))  #216 (line in Coconut source)
        _coconut_where_act_0 = (  #218 (line in Coconut source)
            traced(_coconut_where_name_0, _run_command(params))  #219 (line in Coconut source)
            if  #220 (line in Coconut source)
            _coconut_where_name_0 else liftAction(_run_command(params)))  #221 (line in Coconut source)


# Running a command:


        return (seqM)(  #204 (line in Coconut source)
            putVerbose(  #208 (line in Coconut source)
            _coconut_where_directory_0 + _last(UserCommand, params.opts, _shown_command(params.command))), (  #209 (line in Coconut source)
            quietly(_coconut_where_act_0) if verbosity >= Verbose() else _coconut_where_act_0))  #211 (line in Coconut source)

else:  #197 (line in Coconut source)
    @_coconut_tco  #197 (line in Coconut source)
    @_coconut_match_params('0 opts, params, verbosity', {"opts": 'ShakeOptions', "params": '_Params', "verbosity": 'Verbosity', "return": 'Action[_coconut.typing.Optional[_Finished]]'})  #197 (line in Coconut source)
    def _run_with(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #197 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #197 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #197 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #197 (line in Coconut source)
        if not _coconut_match_check_1:  #199 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("opts" not in _coconut_match_kwargs) and ("params" not in _coconut_match_kwargs):  #199 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_args[0]  #199 (line in Coconut source)
                _coconut_match_set_name_params = _coconut_match_args[1]  #199 (line in Coconut source)
                if not _coconut_match_kwargs:  #199 (line in Coconut source)
                    _coconut_match_check_1 = True  #199 (line in Coconut source)
            if _coconut_match_check_1:  #199 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #199 (line in Coconut source)
                params = _coconut_match_set_name_params  #199 (line in Coconut source)
                if not params.results and not opts.shakeRunCommands:  #202 (line in Coconut source)

                    return _coconut_tail_call_of(pure)(None)  #203 (line in Coconut source)
                else:  #202 (line in Coconut source)
                    _coconut_match_check_1 = False  #199 (line in Coconut source)

        if not _coconut_match_check_1:  #204 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("params" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("verbosity" in _coconut_match_kwargs)):  #204 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("params")  #204 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("verbosity")  #204 (line in Coconut source)
                _coconut_match_set_name_params = _coconut_match_temp_7  #204 (line in Coconut source)
                _coconut_match_set_name_verbosity = _coconut_match_temp_8  #204 (line in Coconut source)
                if not _coconut_match_kwargs:  #204 (line in Coconut source)
                    _coconut_match_check_1 = True  #204 (line in Coconut source)
            if _coconut_match_check_1:  #204 (line in Coconut source)
                params = _coconut_match_set_name_params  #204 (line in Coconut source)
                verbosity = _coconut_match_set_name_verbosity  #204 (line in Coconut source)

                _coconut_where_cwd_0 = _last(Cwd, params.opts, None)  #213 (line in Coconut source)
                _coconut_where_directory_0 = "" if _coconut_where_cwd_0 is None else f"cd {_coconut_where_cwd_0}; "  #214 (line in Coconut source)
                _coconut_where_name_0 = _last(Traced, params.opts, takeBaseName(  #215 (line in Coconut source)
                    params.command[0].split()[0] if Shell() in params.opts else params.command[0]))  #216 (line in Coconut source)
                _coconut_where_act_0 = (traced(_coconut_where_name_0, _run_command(params))  #219 (line in Coconut source)
                    if  #220 (line in Coconut source)
                    _coconut_where_name_0 else liftAction(_run_command(params)))  #221 (line in Coconut source)





                return _coconut_tail_call_of((seqM))(  #210 (line in Coconut source)
                    putVerbose(  #208 (line in Coconut source)
                    _coconut_where_directory_0 + _last(UserCommand, params.opts, _shown_command(params.command))), (  #209 (line in Coconut source)
                    quietly(_coconut_where_act_0) if verbosity >= Verbose() else _coconut_where_act_0))  #211 (line in Coconut source)


        if _coconut_match_check_1 is False:  #197 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _run_with', _coconut_match_args, _coconut_match_kwargs)  #197 (line in Coconut source)




def _environment(opts: T.Tuple[CmdOption, ...]) -> _coconut.typing.Optional[T.Dict[str, str]]:  #228 (line in Coconut source)
    if not any(((isinstance)(opt, (Env, AddEnv, RemEnv, AddPath)) for opt in opts)):  #229 (line in Coconut source)
        return None  #230 (line in Coconut source)
    given = [  #231 (line in Coconut source)
        variable for opt in opts if (isinstance)(opt, Env) for variable in opt.variables]  #232 (line in Coconut source)
    removed = {opt.name for opt in opts if (isinstance)(opt, RemEnv)}  #234 (line in Coconut source)
    added = {opt.name: opt.value for opt in opts if (isinstance)(opt, AddEnv)}  #235 (line in Coconut source)
    kept = ({  #236 (line in Coconut source)
            name: value  #238 (line in Coconut source)
            for name, value in (given or _os.environ.items())  #239 (line in Coconut source)
            if name not in removed}  #240 (line in Coconut source)
        | added)  #242 (line in Coconut source)
    paths = [opt for opt in opts if (isinstance)(opt, AddPath)]  #244 (line in Coconut source)
    name = next((  #245 (line in Coconut source)
            name  #247 (line in Coconut source)
            for name in kept  #248 (line in Coconut source)
            if (name.upper() if _os.name == "nt" else name) == "PATH"),  #249 (line in Coconut source)
        "PATH")  #251 (line in Coconut source)
    return kept if not paths else kept | {name: _os.pathsep.join([  #253 (line in Coconut source)
        *(directory for path in reversed(paths) for directory in path.before),  #254 (line in Coconut source)
        *filter(None, [kept.get(name),]),  #255 (line in Coconut source)
        *(directory for path in paths for directory in path.after)])}  #256 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_environment)  #228 (line in Coconut source)


if TYPE_CHECKING:  #260 (line in Coconut source)
    _Sink = _coconut.TypeAliasType("_Sink", '_coconut.typing.Callable[[bytes], T.Any]')  # type: _coconut.typing.TypeAlias  #260 (line in Coconut source)
else:  #260 (line in Coconut source)
    _Sink = _coconut_type_alias('_Sink', '_coconut.typing.Callable[[bytes], T.Any]', _coconut.globals())  #260 (line in Coconut source)



def _echo(stream: T.TextIO, what: bytes) -> None:  #263 (line in Coconut source)
    if hasattr(stream, "buffer"):  #264 (line in Coconut source)
        stream.flush()  #265 (line in Coconut source)
        stream.buffer.write(what)  #266 (line in Coconut source)
    else:  #267 (line in Coconut source)
        stream.write(what.decode("utf-8", "replace"))  #268 (line in Coconut source)
    stream.flush()  #269 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_echo)  #263 (line in Coconut source)


class _Output(_coconut.typing.NamedTuple("_Output", [("echo", '_coconut.typing.Optional[T.TextIO]'), ("files", 'T.Tuple[T.BinaryIO, ...]'), ("buffers", 'T.Tuple[T.List[bytes], ...]')])):  #272 (line in Coconut source)
    """Where something that a command prints goes."""  #277 (line in Coconut source)
    __slots__ = ()  #272 (line in Coconut source)
    _coconut_is_data = True  #272 (line in Coconut source)
    __match_args__ = ('echo', 'files', 'buffers')  #272 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #272 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #272 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #272 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #272 (line in Coconut source)
    def __eq__(self, other):  #272 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #272 (line in Coconut source)
    def __hash__(self):  #272 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #272 (line in Coconut source)
    if not TYPE_CHECKING:  #272 (line in Coconut source)
        echo: _coconut.typing.Optional[T.TextIO]  #272 (line in Coconut source)
        files: T.Tuple[T.BinaryIO, ...]  #272 (line in Coconut source)
        buffers: T.Tuple[T.List[bytes], ...]  #272 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #272 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #272 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #272 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #272 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #272 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (echo, files, buffers,) = _coconut.data_field_getters(3)  #272 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #272 (line in Coconut source)

    def sinks(self) -> T.List[_Sink]:  #278 (line in Coconut source)
        return [*([_coconut_partial(_echo, self.echo),] if self.echo is not None else []),  #279 (line in Coconut source)
            *map(((lambda _coconut_obj: _coconut_obj.write) if TYPE_CHECKING else _coconut.operator.attrgetter("write")), self.files),  #280 (line in Coconut source)
            *map(((lambda _coconut_obj: _coconut_obj.append) if TYPE_CHECKING else _coconut.operator.attrgetter("append")), self.buffers)]  #281 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('echo', 'files', 'buffers'))  #278 (line in Coconut source)

if TYPE_CHECKING:  #285 (line in Coconut source)
    def _output_handle(output: _Output) -> T.Any:  #285 (line in Coconut source)
# (without copying anything, if possible)
        if _coconut.isinstance(output, _Output) and output.echo is None and _coconut.isinstance(output.files, _coconut.abc.Sequence) and not _coconut.isinstance(output.files, (_coconut.str, _coconut.bytes)) and _coconut.len(output.files) == 0 and _coconut.isinstance(output.buffers, _coconut.abc.Sequence) and not _coconut.isinstance(output.buffers, (_coconut.str, _coconut.bytes)) and _coconut.len(output.buffers) == 0 and _coconut.bool():  #288 (line in Coconut source)
            return _subprocess.DEVNULL  #288 (line in Coconut source)
        if _coconut.isinstance(output, _Output) and output.echo is None and _coconut.isinstance(output.files, _coconut.abc.Sequence) and not _coconut.isinstance(output.files, (_coconut.str, _coconut.bytes)) and _coconut.len(output.files) == 1 and _coconut.isinstance(output.buffers, _coconut.abc.Sequence) and not _coconut.isinstance(output.buffers, (_coconut.str, _coconut.bytes)) and _coconut.len(output.buffers) == 0 and _coconut.bool():  #289 (line in Coconut source)
            file = output.files[0]  # pyright: ignore[reportGeneralTypeIssues]  #289 (line in Coconut source)
            return file  #289 (line in Coconut source)
        if _coconut.isinstance(output, _Output) and _coconut.isinstance(output.files, _coconut.abc.Sequence) and not _coconut.isinstance(output.files, (_coconut.str, _coconut.bytes)) and _coconut.len(output.files) == 0 and _coconut.isinstance(output.buffers, _coconut.abc.Sequence) and not _coconut.isinstance(output.buffers, (_coconut.str, _coconut.bytes)) and _coconut.len(output.buffers) == 0 and _coconut.bool():  #290 (line in Coconut source)
            echo = output.echo  #290 (line in Coconut source)
            if echo is not None:  #290 (line in Coconut source)
                return None  #290 (line in Coconut source)
        return _subprocess.PIPE  #291 (line in Coconut source)


else:  #285 (line in Coconut source)
    @_coconut_match_params('1 output', {"output": '_Output', "return": 'T.Any'})  #285 (line in Coconut source)
    def _output_handle(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #285 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #285 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #285 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #285 (line in Coconut source)
        if not _coconut_match_check_2:  #288 (line in Coconut source)
            if _coconut_match_args_len == 1:  #288 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #288 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, _Output):  #288 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_temp_9 if _coconut_type(_coconut_match_temp_9) is _Output and _coconut.len(_coconut_match_temp_9) == 3 else _coconut_match_data_fields(_coconut_match_temp_9, _Output, '_Output', 3)  #288 (line in Coconut source)
                    if (_coconut_match_temp_10 is not None) and (_coconut_match_temp_10[0] is None):  #288 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_temp_10[1]  #288 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_match_temp_10[2]  #288 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list) or _coconut.isinstance(_coconut_match_temp_11, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_11) == 0) and ((_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list) or _coconut.isinstance(_coconut_match_temp_12, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_12) == 0):  #288 (line in Coconut source)
                            if not _coconut_match_kwargs:  #288 (line in Coconut source)
                                _coconut_match_check_2 = True  #288 (line in Coconut source)
            if _coconut_match_check_2:  #288 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_11, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_12, _coconut.str_like_types)):  #288 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _output_handle\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #288 (line in Coconut source)

                return _subprocess.DEVNULL  #288 (line in Coconut source)

        if not _coconut_match_check_2:  #289 (line in Coconut source)
            if not TYPE_CHECKING:  #289 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], _Output)) if _coconut_match_args_len == 1 else False  #289 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #289 (line in Coconut source)
                if _coconut_match_args_len == 1:  #289 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[0]  #289 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_13, _Output):  #289 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_temp_13 if _coconut_type(_coconut_match_temp_13) is _Output and _coconut.len(_coconut_match_temp_13) == 3 else _coconut_match_data_fields(_coconut_match_temp_13, _Output, '_Output', 3)  #289 (line in Coconut source)
                        if (_coconut_match_temp_14 is not None) and (_coconut_match_temp_14[0] is None):  #289 (line in Coconut source)
                            _coconut_match_temp_15 = _coconut_match_temp_14[1]  #289 (line in Coconut source)
                            _coconut_match_temp_16 = _coconut_match_temp_14[2]  #289 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list) or _coconut.isinstance(_coconut_match_temp_15, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_15) == 1) and ((_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list) or _coconut.isinstance(_coconut_match_temp_16, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_16) == 0):  #289 (line in Coconut source)
                                _coconut_match_set_name_file = _coconut_match_temp_15[0]  #289 (line in Coconut source)
                                if not _coconut_match_kwargs:  #289 (line in Coconut source)
                                    _coconut_match_check_2 = True  #289 (line in Coconut source)
                if _coconut_match_check_2:  #289 (line in Coconut source)
                    file = _coconut_match_set_name_file  #289 (line in Coconut source)
                    if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_15, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_16, _coconut.str_like_types)):  #289 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _output_handle\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #289 (line in Coconut source)

                    return file  #289 (line in Coconut source)

        if not _coconut_match_check_2:  #290 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #290 (line in Coconut source)
                if _coconut_match_args_len == 1:  #290 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[0]  #290 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_17, _Output):  #290 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_temp_17 if _coconut_type(_coconut_match_temp_17) is _Output and _coconut.len(_coconut_match_temp_17) == 3 else _coconut_match_data_fields(_coconut_match_temp_17, _Output, '_Output', 3)  #290 (line in Coconut source)
                        if _coconut_match_temp_18 is not None:  #290 (line in Coconut source)
                            _coconut_match_set_name_echo = _coconut_match_temp_18[0]  #290 (line in Coconut source)
                            _coconut_match_temp_19 = _coconut_match_temp_18[1]  #290 (line in Coconut source)
                            _coconut_match_temp_20 = _coconut_match_temp_18[2]  #290 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_19, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_19, _coconut.list) or _coconut.isinstance(_coconut_match_temp_19, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_19) == 0) and ((_coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_20, _coconut.list) or _coconut.isinstance(_coconut_match_temp_20, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_20) == 0):  #290 (line in Coconut source)
                                if not _coconut_match_kwargs:  #290 (line in Coconut source)
                                    _coconut_match_check_2 = True  #290 (line in Coconut source)
                if _coconut_match_check_2:  #290 (line in Coconut source)
                    echo = _coconut_match_set_name_echo  #290 (line in Coconut source)
                    if echo is not None:  #290 (line in Coconut source)
                        if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_19, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_19, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_19, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_20, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_20, _coconut.str_like_types)):  #290 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _output_handle\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #290 (line in Coconut source)

                        return None  #290 (line in Coconut source)
                    else:  #290 (line in Coconut source)
                        _coconut_match_check_2 = False  #290 (line in Coconut source)

        if not _coconut_match_check_2:  #291 (line in Coconut source)
            if _coconut_match_args_len == 1:  #291 (line in Coconut source)
                if not _coconut_match_kwargs:  #291 (line in Coconut source)
                    _coconut_match_check_2 = True  #291 (line in Coconut source)
            if _coconut_match_check_2:  #291 (line in Coconut source)

                return _subprocess.PIPE  #291 (line in Coconut source)



        if _coconut_match_check_2 is False:  #285 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _output_handle', _coconut_match_args, _coconut_match_kwargs)  #285 (line in Coconut source)




if TYPE_CHECKING:  #294 (line in Coconut source)
    @_coconut_tco  #294 (line in Coconut source)
    def _input_handle(opts: _coconut.typing.Sequence[CmdOption]) -> T.Any:  #294 (line in Coconut source)

        _coconut_case_fields_2 = _coconut_match_fields(None, FileStdin, 'FileStdin', 1)  # type: _coconut_matched_fields  #297 (line in Coconut source)
        if _coconut.isinstance(opts, _coconut.abc.Sequence) and not _coconut.isinstance(opts, (_coconut.str, _coconut.bytes)) and _coconut.len(opts) == 0:  #296 (line in Coconut source)
            return _subprocess.DEVNULL  #296 (line in Coconut source)
        if _coconut.isinstance(opts, _coconut.abc.Sequence) and not _coconut.isinstance(opts, (_coconut.str, _coconut.bytes)) and _coconut.len(opts) == 1 and _coconut.bool():  #297 (line in Coconut source)
            _coconut_case_item_0 = opts[0]  # pyright: ignore[reportGeneralTypeIssues]  #297 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, FileStdin)  #297 (line in Coconut source)
            path = _coconut.fields_of(FileStdin)(_coconut_case_item_0)[0]  #297 (line in Coconut source)
            return open(path, "rb")  #297 (line in Coconut source)
        if all((opt == InheritStdin() for opt in opts)):  #298 (line in Coconut source)
            return None  #298 (line in Coconut source)
        return _subprocess.PIPE  #299 (line in Coconut source)


else:  #294 (line in Coconut source)
    @_coconut_tco  #294 (line in Coconut source)
    @_coconut_match_params('0 opts', {"opts": '_coconut.typing.Sequence[CmdOption]', "return": 'T.Any'})  #294 (line in Coconut source)
    def _input_handle(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #294 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #294 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #294 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #294 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #294 (line in Coconut source)
        if not _coconut_match_check_3:  #296 (line in Coconut source)
            if _coconut_match_args_len == 1:  #296 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0]  #296 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list) or _coconut.isinstance(_coconut_match_temp_21, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_21) == 0):  #296 (line in Coconut source)
                    if not _coconut_match_kwargs:  #296 (line in Coconut source)
                        _coconut_match_check_3 = True  #296 (line in Coconut source)
            if _coconut_match_check_3:  #296 (line in Coconut source)
                if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_21, _coconut.str_like_types)):  #296 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _input_handle\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #296 (line in Coconut source)

                return _subprocess.DEVNULL  #296 (line in Coconut source)

        if not _coconut_match_check_3:  #297 (line in Coconut source)
            if _coconut_match_args_len == 1:  #297 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0]  #297 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_22, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_22, _coconut.list) or _coconut.isinstance(_coconut_match_temp_22, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_22) == 1):  #297 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_temp_22[0]  #297 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_23, FileStdin):  #297 (line in Coconut source)
                        _coconut_match_temp_24 = _coconut_match_fields(_coconut_match_temp_23, FileStdin, 'FileStdin', 1)  # type: _coconut_matched_fields  #297 (line in Coconut source)
                        if _coconut_match_temp_24 is not None:  #297 (line in Coconut source)
                            _coconut_match_set_name_path = _coconut_match_temp_24[0]  #297 (line in Coconut source)
                            if not _coconut_match_kwargs:  #297 (line in Coconut source)
                                _coconut_match_check_3 = True  #297 (line in Coconut source)
            if _coconut_match_check_3:  #297 (line in Coconut source)
                path = _coconut_match_set_name_path  #297 (line in Coconut source)
                if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_22, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_22, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_22, _coconut.str_like_types)):  #297 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _input_handle\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #297 (line in Coconut source)

                return _coconut_tail_call_of(open)(path, "rb")  #297 (line in Coconut source)

        if not _coconut_match_check_3:  #298 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #298 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("opts" in _coconut_match_kwargs)):  #298 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("opts")  #298 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_temp_25  #298 (line in Coconut source)
                if not _coconut_match_kwargs:  #298 (line in Coconut source)
                    _coconut_match_check_3 = True  #298 (line in Coconut source)
            if _coconut_match_check_3:  #298 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #298 (line in Coconut source)
                if all((opt == InheritStdin() for opt in opts)):  #298 (line in Coconut source)

                    return None  #298 (line in Coconut source)
                else:  #298 (line in Coconut source)
                    _coconut_match_check_3 = False  #298 (line in Coconut source)

        if not _coconut_match_check_3:  #299 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #299 (line in Coconut source)
            if _coconut_match_args_len == 1:  #299 (line in Coconut source)
                if not _coconut_match_kwargs:  #299 (line in Coconut source)
                    _coconut_match_check_3 = True  #299 (line in Coconut source)
            if _coconut_match_check_3:  #299 (line in Coconut source)

                return _subprocess.PIPE  #299 (line in Coconut source)



        if _coconut_match_check_3 is False:  #294 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _input_handle', _coconut_match_args, _coconut_match_kwargs)  #294 (line in Coconut source)




if TYPE_CHECKING:  #302 (line in Coconut source)
    @_coconut_tco  #302 (line in Coconut source)
    def _input_bytes(opt: CmdOption) -> bytes:  #302 (line in Coconut source)

        _coconut_case_fields_3 = _coconut_match_fields(None, Stdin, 'Stdin', 1)  # type: _coconut_matched_fields  #304 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, StdinBS, 'StdinBS', 1)  # type: _coconut_matched_fields  #305 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, FileStdin, 'FileStdin', 1)  # type: _coconut_matched_fields  #306 (line in Coconut source)
        if _coconut.isinstance(opt, Stdin):  #304 (line in Coconut source)
            text = _coconut.fields_of(Stdin)(opt)[0]  #304 (line in Coconut source)
            return text.encode("utf-8", "surrogateescape")  #304 (line in Coconut source)
        if _coconut.isinstance(opt, StdinBS):  #305 (line in Coconut source)
            data_ = _coconut.fields_of(StdinBS)(opt)[0]  #305 (line in Coconut source)
            return data_  #305 (line in Coconut source)
        if _coconut.isinstance(opt, FileStdin):  #306 (line in Coconut source)
            path = _coconut.fields_of(FileStdin)(opt)[0]  #306 (line in Coconut source)
            with open(path, "rb") as file:  #307 (line in Coconut source)
                return file.read()  #308 (line in Coconut source)

            return None  #306 (line in Coconut source)
        return b""  #309 (line in Coconut source)


else:  #302 (line in Coconut source)
    @_coconut_tco  #302 (line in Coconut source)
    @_coconut_match_params('1 opt', {"opt": 'CmdOption', "return": 'bytes'})  #302 (line in Coconut source)
    def _input_bytes(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #302 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #302 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #302 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #302 (line in Coconut source)
        if not _coconut_match_check_4:  #304 (line in Coconut source)
            if _coconut_match_args_len == 1:  #304 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0]  #304 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_26, Stdin):  #304 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_fields(_coconut_match_temp_26, Stdin, 'Stdin', 1)  # type: _coconut_matched_fields  #304 (line in Coconut source)
                    if _coconut_match_temp_27 is not None:  #304 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_27[0]  #304 (line in Coconut source)
                        if not _coconut_match_kwargs:  #304 (line in Coconut source)
                            _coconut_match_check_4 = True  #304 (line in Coconut source)
            if _coconut_match_check_4:  #304 (line in Coconut source)
                text = _coconut_match_set_name_text  #304 (line in Coconut source)

                return _coconut_tail_call_of(text.encode)("utf-8", "surrogateescape")  #304 (line in Coconut source)

        if not _coconut_match_check_4:  #305 (line in Coconut source)
            if _coconut_match_args_len == 1:  #305 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0]  #305 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_28, StdinBS):  #305 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_fields(_coconut_match_temp_28, StdinBS, 'StdinBS', 1)  # type: _coconut_matched_fields  #305 (line in Coconut source)
                    if _coconut_match_temp_29 is not None:  #305 (line in Coconut source)
                        _coconut_match_set_name_data_ = _coconut_match_temp_29[0]  #305 (line in Coconut source)
                        if not _coconut_match_kwargs:  #305 (line in Coconut source)
                            _coconut_match_check_4 = True  #305 (line in Coconut source)
            if _coconut_match_check_4:  #305 (line in Coconut source)
                data_ = _coconut_match_set_name_data_  #305 (line in Coconut source)

                return data_  #305 (line in Coconut source)

        if not _coconut_match_check_4:  #306 (line in Coconut source)
            if _coconut_match_args_len == 1:  #306 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0]  #306 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_30, FileStdin):  #306 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_fields(_coconut_match_temp_30, FileStdin, 'FileStdin', 1)  # type: _coconut_matched_fields  #306 (line in Coconut source)
                    if _coconut_match_temp_31 is not None:  #306 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_31[0]  #306 (line in Coconut source)
                        if not _coconut_match_kwargs:  #306 (line in Coconut source)
                            _coconut_match_check_4 = True  #306 (line in Coconut source)
            if _coconut_match_check_4:  #306 (line in Coconut source)
                path = _coconut_match_set_name_path  #306 (line in Coconut source)

                with open(path, "rb") as file:  #307 (line in Coconut source)
                    return file.read()  #308 (line in Coconut source)

        if not _coconut_match_check_4:  #309 (line in Coconut source)
            if _coconut_match_args_len == 1:  #309 (line in Coconut source)
                if not _coconut_match_kwargs:  #309 (line in Coconut source)
                    _coconut_match_check_4 = True  #309 (line in Coconut source)
            if _coconut_match_check_4:  #309 (line in Coconut source)

                return b""  #309 (line in Coconut source)



        if _coconut_match_check_4 is False:  #302 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _input_bytes', _coconut_match_args, _coconut_match_kwargs)  #302 (line in Coconut source)




class _Running(_coconut.typing.NamedTuple("_Running", [("popen", '_subprocess.Popen[bytes]'), ("pumps", 'T.List[_coconut.typing.Callable[[], None]]'), ("files", 'T.List[T.BinaryIO]'), ("start", 'float'), ("out", 'T.List[bytes]'), ("err", 'T.List[bytes]'), ("both", 'T.List[bytes]'), ("kept", 'T.List[bytes]')])):  #312 (line in Coconut source)
    """A command that's running."""  #325 (line in Coconut source)


    __slots__ = ()  #312 (line in Coconut source)
    _coconut_is_data = True  #312 (line in Coconut source)
    __match_args__ = ('popen', 'pumps', 'files', 'start', 'out', 'err', 'both', 'kept')  #312 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #312 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #312 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #312 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #312 (line in Coconut source)
    def __eq__(self, other):  #312 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #312 (line in Coconut source)
    def __hash__(self):  #312 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #312 (line in Coconut source)
    if not TYPE_CHECKING:  #312 (line in Coconut source)
        popen: _subprocess.Popen[bytes]  #312 (line in Coconut source)
        pumps: T.List[_coconut.typing.Callable[[], None]]  #312 (line in Coconut source)
        files: T.List[T.BinaryIO]  #312 (line in Coconut source)
        start: float  #312 (line in Coconut source)
        out: T.List[bytes]  #312 (line in Coconut source)
        err: T.List[bytes]  #312 (line in Coconut source)
        both: T.List[bytes]  #312 (line in Coconut source)
        kept: T.List[bytes]  #312 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #312 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #312 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #312 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #312 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #312 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (popen, pumps, files, start, out, err, both, kept,) = _coconut.data_field_getters(8)  #312 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #312 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('popen', 'pumps', 'files', 'start', 'out', 'err', 'both', 'kept'))  #312 (line in Coconut source)

def _pump(pipe: T.IO[bytes], sinks: T.List[_Sink]) -> None:  #328 (line in Coconut source)
    with pipe:  #329 (line in Coconut source)
        consume(  #330 (line in Coconut source)
            (sink(chunk)  #331 (line in Coconut source)
            for chunk in iter((lambda: pipe.read(1 << 16)), b"")  #332 (line in Coconut source)
            for sink in sinks))  #333 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pump)  #328 (line in Coconut source)


def _feed(pipe: T.IO[bytes], opts: _coconut.typing.Sequence[CmdOption]) -> None:  #337 (line in Coconut source)
    try:  #338 (line in Coconut source)
        with pipe:  #339 (line in Coconut source)
            consume(map(_coconut_base_compose(_input_bytes, (pipe.write, 0, False)), opts))  #340 (line in Coconut source)
    except BrokenPipeError:  #341 (line in Coconut source)
# (it didn't want all of its input)
        return  #343 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_feed)  #337 (line in Coconut source)


def _command_line(params: _Params) -> T.List[str]:  #346 (line in Coconut source)
    return ([_os.environ.get("COMSPEC", "cmd.exe"), "/d/q/c"] if _os.name == "nt" else ["/bin/sh", "-c"]) + [  #347 (line in Coconut source)
        " ".join(params.command),  #348 (line in Coconut source)
        ] if Shell() in params.opts else params.command  #349 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_command_line)  #346 (line in Coconut source)


_output_results = {"Stdout", "StdoutTrim", "StdoutBS"}  #352 (line in Coconut source)
_error_results = {"Stderr", "StderrBS"}  #353 (line in Coconut source)
_both_results = {"Stdouterr", "StdouterrBS"}  #354 (line in Coconut source)


def _start(params: _Params) -> _Running:  #357 (line in Coconut source)
    opts = params.opts  #358 (line in Coconut source)
    wanted = {result.name for result in params.results}  #359 (line in Coconut source)
    in_background = "Process" in wanted  #360 (line in Coconut source)
    inputs = [  #361 (line in Coconut source)
        opt for opt in opts if (isinstance)(opt, (Stdin, StdinBS, FileStdin, InheritStdin))]  #362 (line in Coconut source)
    out_paths = [opt.path for opt in opts if (isinstance)(opt, FileStdout)]  #364 (line in Coconut source)
    err_paths = [opt.path for opt in opts if (isinstance)(opt, FileStderr)]  #365 (line in Coconut source)
    files = {  #366 (line in Coconut source)
        path: open(path, "wb", buffering=0)  #367 (line in Coconut source)
        for path in dict.fromkeys(out_paths + err_paths)}  #368 (line in Coconut source)
    out: T.List[bytes] = []  #370 (line in Coconut source)
    err: T.List[bytes] = []  #371 (line in Coconut source)
    both: T.List[bytes] = []  #372 (line in Coconut source)
    kept: T.List[bytes] = []  #373 (line in Coconut source)

    def output(  #375 (line in Coconut source)
        own: T.Set[str],  #376 (line in Coconut source)
        stream: T.TextIO,  #377 (line in Coconut source)
        paths: T.List[str],  #378 (line in Coconut source)
        echo: type,  #379 (line in Coconut source)
        keep: bool,  #380 (line in Coconut source)
        buffer: T.List[bytes]):  #381 (line in Coconut source)
        return _Output(  #382 (line in Coconut source)
            stream if _last(  #383 (line in Coconut source)
                echo, opts, not (own | _both_results) & wanted and not paths  #384 (line in Coconut source)
            ) else None,  #385 (line in Coconut source)
            tuple((files[path] for path in dict.fromkeys(paths))), (  #386 (line in Coconut source)
                *([buffer,] if own & wanted else []),  #388 (line in Coconut source)
                *([both,] if _both_results & wanted else []),  #389 (line in Coconut source)
                *([kept,] if keep else [])))  #390 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(output, None, lambda: {"T": lambda: T, "str": lambda: str,  #375 (line in Coconut source)
        "type": lambda: type,  #379 (line in Coconut source)
        "bool": lambda: bool,  #380 (line in Coconut source)
        "bytes": lambda: bytes})  #381 (line in Coconut source)


    out_to = output(  #394 (line in Coconut source)
        _output_results,  #395 (line in Coconut source)
        _sys.stdout,  #396 (line in Coconut source)
        out_paths,  #397 (line in Coconut source)
        EchoStdout,  #398 (line in Coconut source)
        _last(WithStdout, opts, False) and not in_background,  #399 (line in Coconut source)
        out)  #400 (line in Coconut source)
    err_to = output(  #402 (line in Coconut source)
        _error_results,  #403 (line in Coconut source)
        _sys.stderr,  #404 (line in Coconut source)
        err_paths,  #405 (line in Coconut source)
        EchoStderr,  #406 (line in Coconut source)
        _last(WithStderr, opts, True) and not in_background,  #407 (line in Coconut source)
        err)  #408 (line in Coconut source)
    directories = [opt.directory for opt in opts if (isinstance)(opt, Cwd)]  #410 (line in Coconut source)
    popen: _subprocess.Popen[bytes] = T.cast(T.Any, _subprocess.Popen)(  #411 (line in Coconut source)
        _command_line(params),  #412 (line in Coconut source)
        cwd=_os.path.join(*directories) if directories else None,  #413 (line in Coconut source)
        env=_environment(opts),  #414 (line in Coconut source)
        stdin=_input_handle(inputs),  #415 (line in Coconut source)
        stdout=_output_handle(out_to),  #416 (line in Coconut source)
        stderr=_output_handle(err_to),  #417 (line in Coconut source)
        bufsize=0,  #418 (line in Coconut source)
        close_fds=CloseFileHandles() in opts,  #419 (line in Coconut source)
        **(_new_group() if NoProcessGroup() not in opts else {}))  #420 (line in Coconut source)
    return _Running(  #422 (line in Coconut source)
        popen, [*(  #423 (line in Coconut source)
                [lambda: _feed(T.cast(T.Any, popen.stdin), inputs),]  #426 (line in Coconut source)
                if popen.stdin is not None  #427 (line in Coconut source)
                else []), *(  #428 (line in Coconut source)
                [lambda: _pump(T.cast(T.Any, popen.stdout), out_to.sinks()),]  #431 (line in Coconut source)
                if popen.stdout is not None  #432 (line in Coconut source)
                else []), *(  #433 (line in Coconut source)
                [lambda: _pump(T.cast(T.Any, popen.stderr), err_to.sinks()),]  #436 (line in Coconut source)
                if popen.stderr is not None  #437 (line in Coconut source)
                else [])],  #438 (line in Coconut source)
        list(files.values()),  #441 (line in Coconut source)
        _time.monotonic(),  #442 (line in Coconut source)
        out,  #443 (line in Coconut source)
        err,  #444 (line in Coconut source)
        both,  #445 (line in Coconut source)
        kept)  #446 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_start)  #357 (line in Coconut source)


def _signal_group(popen: _subprocess.Popen[bytes], sig: int) -> None:  #450 (line in Coconut source)
    try:  #451 (line in Coconut source)
        _os.killpg(popen.pid, sig)  #452 (line in Coconut source)
    except (ProcessLookupError, PermissionError):  #453 (line in Coconut source)
# (they have all ended)
        return  #455 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_signal_group)  #450 (line in Coconut source)


def _ends_within(popen: _subprocess.Popen[bytes], seconds: float) -> bool:  #458 (line in Coconut source)
    try:  #459 (line in Coconut source)
        popen.wait(seconds)  #460 (line in Coconut source)
        return True  #461 (line in Coconut source)
    except _subprocess.TimeoutExpired:  #462 (line in Coconut source)
        return False  #463 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ends_within)  #458 (line in Coconut source)


def _abort(params: _Params, popen: _subprocess.Popen[bytes]) -> (_coconut.typing.Tuple[()]):  #466 (line in Coconut source)
    """Stops a command, and what it started, which get some time to end by themselves."""  #467 (line in Coconut source)
    in_group = _os.name != "nt" and NoProcessGroup() not in params.opts  #468 (line in Coconut source)
    if in_group:  #469 (line in Coconut source)
        _signal_group(popen, _signal.SIGINT)  #470 (line in Coconut source)
    if not (in_group and _ends_within(popen, 3)):  #471 (line in Coconut source)
        popen.terminate()  #472 (line in Coconut source)
    if not _ends_within(popen, 3):  #473 (line in Coconut source)
        popen.kill()  #474 (line in Coconut source)
    if in_group:  #475 (line in Coconut source)
        _signal_group(popen, _signal.SIGKILL)  #476 (line in Coconut source)
    return ()  #477 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_abort)  #466 (line in Coconut source)


def _close_all(files: T.List[T.BinaryIO]) -> (_coconut.typing.Tuple[()]):  #480 (line in Coconut source)
    return ((lambda _: ())(consume(map(((lambda _coconut_obj: _coconut_obj.close()) if TYPE_CHECKING else _coconut.operator.methodcaller("close")), files))))  #481 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_close_all)  #480 (line in Coconut source)


@_coconut_tco  #485 (line in Coconut source)
def _run_command(params: _Params) -> IO[_Finished]:  #485 (line in Coconut source)
    return _coconut_tail_call_of(mask(lambda restore: IO(lambda: _start(params)).__bind__(  #486 (line in Coconut source)
        lambda running: (onException)(restore(_go_on(params, running)), IO(  #487 (line in Coconut source)
            lambda: _abort(params, running.popen)))  #488 (line in Coconut source)
        )).__bind__)(lambda finished: _check(params, finished[0], finished[1]))  #490 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_command)  #485 (line in Coconut source)


@do  #493 (line in Coconut source)
async def _go_on(params: _Params, running: _Running) -> IO[(_coconut.typing.Tuple[_Finished, T.List[bytes]])]:  #494 (line in Coconut source)
    pumps = await mapM((lambda pump: async_(IO(pump))), running.pumps)  #495 (line in Coconut source)
    done = (finally_)(mapM_(wait, pumps), IO(lambda: _close_all(running.files)))  #496 (line in Coconut source)
    if Process in params.results:  #497 (line in Coconut source)
        await async_(done)  #498 (line in Coconut source)
        return pure((_finished(params, running, ExitSuccess()), []))  #499 (line in Coconut source)
# (a thread that waits for a process can't be interrupted, but this one can)
    process = await async_(IO(running.popen.wait))  #501 (line in Coconut source)
    seconds = _last(Timeout, params.opts, None)  #502 (line in Coconut source)
    stop = (  #503 (line in Coconut source)
        pure(())  #504 (line in Coconut source)
        if seconds is None  #505 (line in Coconut source)
        else (seqM)(sleep(seconds), IO(lambda: _abort(params, running.popen))))  #506 (line in Coconut source)
    code = await withAsync(stop, lambda _: (seqM)(done, wait(process)))  #508 (line in Coconut source)
    return pure((  #509 (line in Coconut source)
            _finished(params, running, ExitFailure(code) if code else ExitSuccess()),  #511 (line in Coconut source)
            running.kept))  #512 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_go_on)  #493 (line in Coconut source)


def _finished(  #517 (line in Coconut source)
    params: _Params,  #518 (line in Coconut source)
    running: _Running,  #519 (line in Coconut source)
    code: ExitCode) -> _Finished:  #520 (line in Coconut source)
    return _Finished(  #521 (line in Coconut source)
        running.popen,  #522 (line in Coconut source)
        code,  #523 (line in Coconut source)
        b"".join(running.out),  #524 (line in Coconut source)
        b"".join(running.err),  #525 (line in Coconut source)
        b"".join(running.both),  #526 (line in Coconut source)
        _time.monotonic() - running.start,  #527 (line in Coconut source)
        _last(UserCommand, params.opts, _shown_command(params.command)),  #528 (line in Coconut source)
        BinaryPipes() in params.opts)  #529 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_finished)  #517 (line in Coconut source)


@_coconut_tco  #533 (line in Coconut source)
def _check(params: _Params, finished: _Finished, kept: T.List[bytes]) -> IO[_Finished]:  #533 (line in Coconut source)
    if finished.code == ExitSuccess() or Exit in params.results:  #535 (line in Coconut source)
        return _coconut_tail_call_of(pure)(finished)  #535 (line in Coconut source)
    return _coconut_tail_call_of(throwIO)(OSError(_failure(params, finished, kept)))  #536 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check)  #533 (line in Coconut source)


def _failure(params: _Params, finished: _Finished, kept: T.List[bytes]) -> str:  #540 (line in Coconut source)
    actual = _shown_command(_command_line(params))  #541 (line in Coconut source)
    directories = [opt.directory for opt in params.opts if (isinstance)(opt, Cwd)]  #542 (line in Coconut source)
    captured = (  #543 (line in Coconut source)
        (["Stderr",] if _last(WithStderr, params.opts, True) else [])  #544 (line in Coconut source)
        + (["Stdout",] if _last(WithStdout, params.opts, False) else []))  #545 (line in Coconut source)
    text = b"".join(kept).decode("utf-8", "replace").lstrip("\n")  #547 (line in Coconut source)
    return "\n".join([  #548 (line in Coconut source)
        f"Development.Shake.{params.name}, system command failed",  #549 (line in Coconut source)
        f"Command line: {actual}", *(  #550 (line in Coconut source)
            [f"Original command line: {finished.line}",]  #552 (line in Coconut source)
            if finished.line != actual  #553 (line in Coconut source)
            else []), *(  #554 (line in Coconut source)
            [f"Current directory: {_os.path.realpath(_os.path.join(*directories))}",]  #557 (line in Coconut source)
            if directories  #558 (line in Coconut source)
            else []),  #559 (line in Coconut source)
        f"Exit code: {T.cast(T.Any, finished.code).code}",  #561 (line in Coconut source)
        "Stderr not captured because WithStderr False was used" if not captured  #562 (line in Coconut source)
        else f"{' and '.join(captured)} {('was' if len(captured) == 1 else 'were')} empty" if not text  #563 (line in Coconut source)
        else f"{' and '.join(captured)}:\n{text}"])  #564 (line in Coconut source)


# What's exported:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_failure)  #540 (line in Coconut source)


if TYPE_CHECKING:  #571 (line in Coconut source)
    _coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #571 (line in Coconut source)
    _coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #571 (line in Coconut source)
    _coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #571 (line in Coconut source)
    _coconut_typevar_D_0 = _coconut.typing.TypeVar("_coconut_typevar_D_0", infer_variance=True)  #571 (line in Coconut source)
    @_coconut.typing.overload  #571 (line in Coconut source)
    @_coconut_tco  #571 (line in Coconut source)
    def cmd(results: CmdResult[_coconut_typevar_A_1], *args: T.Any) -> Action[_coconut_typevar_A_1]:  #571 (line in Coconut source)
        """
    cmd :: CmdArguments args => args :-> Action r
    -- runs a command, and gives what its first argument asks for: something
    --  like Stdout or Exit, or a tuple of them. The other arguments are
    --  strings, which are split into words; lists of strings, which aren't;
    --  CmdOptions; and Maybes of any of those.
    """  #571 (line in Coconut source)

        return (fmap)(  #589 (line in Coconut source)
            _coconut_partial(_results_of, results),  #590 (line in Coconut source)
            _run_action(_params("cmd", results, args)))  #589 (line in Coconut source)


    @_coconut.typing.overload  #571 (line in Coconut source)
    @_coconut_tco  #571 (line in Coconut source)
    def cmd(results: (_coconut.typing.Tuple[CmdResult[_coconut_typevar_A_1], CmdResult[_coconut_typevar_B_0]]), *args: T.Any) -> Action[(_coconut.typing.Tuple[_coconut_typevar_A_1, _coconut_typevar_B_0])]:  #571 (line in Coconut source)
        """
    cmd :: CmdArguments args => args :-> Action r
    -- runs a command, and gives what its first argument asks for: something
    --  like Stdout or Exit, or a tuple of them. The other arguments are
    --  strings, which are split into words; lists of strings, which aren't;
    --  CmdOptions; and Maybes of any of those.
    """  #571 (line in Coconut source)

        return (fmap)(  #589 (line in Coconut source)
            _coconut_partial(_results_of, results),  #590 (line in Coconut source)
            _run_action(_params("cmd", results, args)))  #589 (line in Coconut source)


    @_coconut.typing.overload  #571 (line in Coconut source)
    @_coconut_tco  #571 (line in Coconut source)
    def cmd(results: (_coconut.typing.Tuple[CmdResult[_coconut_typevar_A_1], CmdResult[_coconut_typevar_B_0], CmdResult[_coconut_typevar_C_0]]), *args: T.Any) -> Action[(_coconut.typing.Tuple[_coconut_typevar_A_1, _coconut_typevar_B_0, _coconut_typevar_C_0])]:  #571 (line in Coconut source)
        """
    cmd :: CmdArguments args => args :-> Action r
    -- runs a command, and gives what its first argument asks for: something
    --  like Stdout or Exit, or a tuple of them. The other arguments are
    --  strings, which are split into words; lists of strings, which aren't;
    --  CmdOptions; and Maybes of any of those.
    """  #571 (line in Coconut source)

        return (fmap)(  #589 (line in Coconut source)
            _coconut_partial(_results_of, results),  #590 (line in Coconut source)
            _run_action(_params("cmd", results, args)))  #589 (line in Coconut source)


    @_coconut.typing.overload  #571 (line in Coconut source)
    @_coconut_tco  #571 (line in Coconut source)
    def cmd(results: (_coconut.typing.Tuple[CmdResult[_coconut_typevar_A_1], CmdResult[_coconut_typevar_B_0], CmdResult[_coconut_typevar_C_0], CmdResult[_coconut_typevar_D_0]]), *args: T.Any) -> Action[(_coconut.typing.Tuple[_coconut_typevar_A_1, _coconut_typevar_B_0, _coconut_typevar_C_0, _coconut_typevar_D_0])]:  #571 (line in Coconut source)
        """
    cmd :: CmdArguments args => args :-> Action r
    -- runs a command, and gives what its first argument asks for: something
    --  like Stdout or Exit, or a tuple of them. The other arguments are
    --  strings, which are split into words; lists of strings, which aren't;
    --  CmdOptions; and Maybes of any of those.
    """  #571 (line in Coconut source)

        return (fmap)(  #589 (line in Coconut source)
            _coconut_partial(_results_of, results),  #590 (line in Coconut source)
            _run_action(_params("cmd", results, args)))  #589 (line in Coconut source)


    @_coconut_tco  #571 (line in Coconut source)
    def cmd(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #571 (line in Coconut source)
        """
    cmd :: CmdArguments args => args :-> Action r
    -- runs a command, and gives what its first argument asks for: something
    --  like Stdout or Exit, or a tuple of them. The other arguments are
    --  strings, which are split into words; lists of strings, which aren't;
    --  CmdOptions; and Maybes of any of those.
    """  #571 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #571 (line in Coconut source)
else:  #571 (line in Coconut source)
    @_coconut_tco  #571 (line in Coconut source)
    @_coconut_match_params('0 results, *args')  #571 (line in Coconut source)
    def cmd(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #571 (line in Coconut source)
        """
    cmd :: CmdArguments args => args :-> Action r
    -- runs a command, and gives what its first argument asks for: something
    --  like Stdout or Exit, or a tuple of them. The other arguments are
    --  strings, which are split into words; lists of strings, which aren't;
    --  CmdOptions; and Maybes of any of those.
    """  #571 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #571 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #571 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #571 (line in Coconut source)
        if not _coconut_match_check_5:  #589 (line in Coconut source)
            if _coconut_match_args_len >= 1 and not _coconut_match_kwargs or ((_coconut_match_args_len > 0) != ("results" in _coconut_match_kwargs)):  #589 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1:]  #589 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("results")  #589 (line in Coconut source)
                _coconut_match_set_name_results = _coconut_match_temp_32  #589 (line in Coconut source)
                if not _coconut_match_kwargs:  #589 (line in Coconut source)
                    _coconut_match_check_5 = True  #589 (line in Coconut source)
            if _coconut_match_check_5:  #589 (line in Coconut source)
                results = _coconut_match_set_name_results  #589 (line in Coconut source)
                args = _coconut_match_set_name_args  #589 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(  #589 (line in Coconut source)
                    _coconut_partial(_results_of, results),  #590 (line in Coconut source)
                    _run_action(_params("cmd", results, args)))  #589 (line in Coconut source)



        if _coconut_match_check_5 is False:  #571 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def cmd[A, B, C, D]', _coconut_match_args, _coconut_match_kwargs)  #571 (line in Coconut source)




@_coconut_tco  #594 (line in Coconut source)
def cmd_(*args: T.Any) -> Action[Unit]:  #594 (line in Coconut source)
    """
    cmd_ :: CmdArguments args => args :-> Action ()
    -- runs a command, whose failure is an error
    """  #598 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda _: (), _run_action(_params("cmd_", (), args)))  #599 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cmd_)  #594 (line in Coconut source)


if TYPE_CHECKING:  #602 (line in Coconut source)
    _coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #602 (line in Coconut source)
    _coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #602 (line in Coconut source)
    _coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #602 (line in Coconut source)
    _coconut_typevar_D_1 = _coconut.typing.TypeVar("_coconut_typevar_D_1", infer_variance=True)  #602 (line in Coconut source)
    @_coconut.typing.overload  #602 (line in Coconut source)
    @_coconut_tco  #602 (line in Coconut source)
    def cmdIO(results: CmdResult[_coconut_typevar_A_2], *args: T.Any) -> IO[_coconut_typevar_A_2]:  #602 (line in Coconut source)
        """
    cmd :: CmdArguments args => args :-> IO r
    -- cmd in IO, for outside of a build
    """  #602 (line in Coconut source)

        return (fmap)(  #617 (line in Coconut source)
            _coconut_partial(_results_of, results),  #618 (line in Coconut source)
            _run_command(_params("cmd", results, args)))  #617 (line in Coconut source)


    @_coconut.typing.overload  #602 (line in Coconut source)
    @_coconut_tco  #602 (line in Coconut source)
    def cmdIO(results: (_coconut.typing.Tuple[CmdResult[_coconut_typevar_A_2], CmdResult[_coconut_typevar_B_1]]), *args: T.Any) -> IO[(_coconut.typing.Tuple[_coconut_typevar_A_2, _coconut_typevar_B_1])]:  #602 (line in Coconut source)
        """
    cmd :: CmdArguments args => args :-> IO r
    -- cmd in IO, for outside of a build
    """  #602 (line in Coconut source)

        return (fmap)(  #617 (line in Coconut source)
            _coconut_partial(_results_of, results),  #618 (line in Coconut source)
            _run_command(_params("cmd", results, args)))  #617 (line in Coconut source)


    @_coconut.typing.overload  #602 (line in Coconut source)
    @_coconut_tco  #602 (line in Coconut source)
    def cmdIO(results: (_coconut.typing.Tuple[CmdResult[_coconut_typevar_A_2], CmdResult[_coconut_typevar_B_1], CmdResult[_coconut_typevar_C_1]]), *args: T.Any) -> IO[(_coconut.typing.Tuple[_coconut_typevar_A_2, _coconut_typevar_B_1, _coconut_typevar_C_1])]:  #602 (line in Coconut source)
        """
    cmd :: CmdArguments args => args :-> IO r
    -- cmd in IO, for outside of a build
    """  #602 (line in Coconut source)

        return (fmap)(  #617 (line in Coconut source)
            _coconut_partial(_results_of, results),  #618 (line in Coconut source)
            _run_command(_params("cmd", results, args)))  #617 (line in Coconut source)


    @_coconut.typing.overload  #602 (line in Coconut source)
    @_coconut_tco  #602 (line in Coconut source)
    def cmdIO(results: (_coconut.typing.Tuple[CmdResult[_coconut_typevar_A_2], CmdResult[_coconut_typevar_B_1], CmdResult[_coconut_typevar_C_1], CmdResult[_coconut_typevar_D_1]]), *args: T.Any) -> IO[(_coconut.typing.Tuple[_coconut_typevar_A_2, _coconut_typevar_B_1, _coconut_typevar_C_1, _coconut_typevar_D_1])]:  #602 (line in Coconut source)
        """
    cmd :: CmdArguments args => args :-> IO r
    -- cmd in IO, for outside of a build
    """  #602 (line in Coconut source)

        return (fmap)(  #617 (line in Coconut source)
            _coconut_partial(_results_of, results),  #618 (line in Coconut source)
            _run_command(_params("cmd", results, args)))  #617 (line in Coconut source)


    @_coconut_tco  #602 (line in Coconut source)
    def cmdIO(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #602 (line in Coconut source)
        """
    cmd :: CmdArguments args => args :-> IO r
    -- cmd in IO, for outside of a build
    """  #602 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #602 (line in Coconut source)
else:  #602 (line in Coconut source)
    @_coconut_tco  #602 (line in Coconut source)
    @_coconut_match_params('0 results, *args')  #602 (line in Coconut source)
    def cmdIO(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #602 (line in Coconut source)
        """
    cmd :: CmdArguments args => args :-> IO r
    -- cmd in IO, for outside of a build
    """  #602 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #602 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #602 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #602 (line in Coconut source)
        if not _coconut_match_check_6:  #617 (line in Coconut source)
            if _coconut_match_args_len >= 1 and not _coconut_match_kwargs or ((_coconut_match_args_len > 0) != ("results" in _coconut_match_kwargs)):  #617 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1:]  #617 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("results")  #617 (line in Coconut source)
                _coconut_match_set_name_results = _coconut_match_temp_33  #617 (line in Coconut source)
                if not _coconut_match_kwargs:  #617 (line in Coconut source)
                    _coconut_match_check_6 = True  #617 (line in Coconut source)
            if _coconut_match_check_6:  #617 (line in Coconut source)
                results = _coconut_match_set_name_results  #617 (line in Coconut source)
                args = _coconut_match_set_name_args  #617 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(  #617 (line in Coconut source)
                    _coconut_partial(_results_of, results),  #618 (line in Coconut source)
                    _run_command(_params("cmd", results, args)))  #617 (line in Coconut source)



        if _coconut_match_check_6 is False:  #602 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def cmdIO[A, B, C, D]', _coconut_match_args, _coconut_match_kwargs)  #602 (line in Coconut source)




@_coconut_tco  #622 (line in Coconut source)
def cmdIO_(*args: T.Any) -> IO[Unit]:  #622 (line in Coconut source)
    """
    cmd_ :: CmdArguments args => args :-> IO ()
    """  #625 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda _: (), _run_command(_params("cmd_", (), args)))  #626 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cmdIO_)  #622 (line in Coconut source)


@_coconut_tco  #629 (line in Coconut source)
def command(  #629 (line in Coconut source)
    results: T.Any,  #630 (line in Coconut source)
    opts: _coconut.typing.Sequence[CmdOption],  #631 (line in Coconut source)
    program: str,  #632 (line in Coconut source)
    args: _coconut.typing.Sequence[str]  #633 (line in Coconut source)
    ) -> Action[T.Any]:  #634 (line in Coconut source)
    """
    command :: CmdResult r => [CmdOption] -> String -> [String] -> Action r
    -- cmd, with a program and its arguments, which aren't split
    """  #638 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(  #639 (line in Coconut source)
        _coconut_partial(_results_of, results),  #640 (line in Coconut source)
        _run_action(_Params("command", _as_results(results), tuple(opts), [program, *args])))  #639 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(command)  #629 (line in Coconut source)


@_coconut_tco  #644 (line in Coconut source)
def command_(opts: _coconut.typing.Sequence[CmdOption], program: str, args: _coconut.typing.Sequence[str]) -> Action[Unit]:  #644 (line in Coconut source)
    """
    command_ :: [CmdOption] -> String -> [String] -> Action ()
    """  #647 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda _: (), _run_action(_Params("command_", (), tuple(opts), [program, *args])))  #648 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(command_)  #644 (line in Coconut source)


@_coconut_tco  #651 (line in Coconut source)
def addPath(before: _coconut.typing.Sequence[str], after: _coconut.typing.Sequence[str]) -> IO[CmdOption]:  #651 (line in Coconut source)
    """
    addPath :: MonadIO m => [String] -> [String] -> m CmdOption
    -- the environment as it is now, with more directories in PATH
    """  #655 (line in Coconut source)
    return _coconut_tail_call_of(IO)(  #656 (line in Coconut source)
        lambda: Env(  #657 (line in Coconut source)
            list(  #658 (line in Coconut source)
                T.cast(T.Dict[str, str], _environment((AddPath(before, after),))).items())))  #659 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addPath)  #651 (line in Coconut source)


@_coconut_tco  #665 (line in Coconut source)
def addEnv(variables: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]) -> IO[CmdOption]:  #665 (line in Coconut source)
    """
    addEnv :: MonadIO m => [(String, String)] -> m CmdOption
    -- the environment as it is now, with more variables
    """  #669 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: Env(list((dict(_os.environ) | dict(variables)).items())))  #670 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addEnv)  #665 (line in Coconut source)


__all__ = [  #673 (line in Coconut source)
    "CmdResult",  #674 (line in Coconut source)
    "Exit",  #675 (line in Coconut source)
    "Stdout",  #676 (line in Coconut source)
    "StdoutTrim",  #677 (line in Coconut source)
    "Stderr",  #678 (line in Coconut source)
    "Stdouterr",  #679 (line in Coconut source)
    "StdoutBS",  #680 (line in Coconut source)
    "StderrBS",  #681 (line in Coconut source)
    "StdouterrBS",  #682 (line in Coconut source)
    "CmdTime",  #683 (line in Coconut source)
    "CmdLine",  #684 (line in Coconut source)
    "Process",  #685 (line in Coconut source)
    "cmd",  #686 (line in Coconut source)
    "cmd_",  #687 (line in Coconut source)
    "cmdIO",  #688 (line in Coconut source)
    "cmdIO_",  #689 (line in Coconut source)
    "command",  #690 (line in Coconut source)
    "command_",  #691 (line in Coconut source)
    "addPath",  #692 (line in Coconut source)
    "addEnv"]  #693 (line in Coconut source)
