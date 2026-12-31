#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x262306cd

# Compiled with Coconut version 3.4.0-post_dev117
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
    _coconut_header_info = ('3.4.0-post_dev117', '39', True)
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
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-2])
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, filter, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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
        raise _coconut.missing_package(_coconut_imp_err)  #18 (line in Coconut source)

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


class _Finished(_coconut.NamedTuple("_Finished", [("popen", '_subprocess.Popen[bytes]'), ("code", 'ExitCode'), ("out", 'bytes'), ("err", 'bytes'), ("both", 'bytes'), ("seconds", 'float'), ("line", 'str'), ("binary", 'bool')])):  #72 (line in Coconut source)
    """A command that has run."""  #82 (line in Coconut source)


    __slots__ = ()  #72 (line in Coconut source)
    _coconut_is_data = True  #72 (line in Coconut source)
    __match_args__ = ('popen', 'code', 'out', 'err', 'both', 'seconds', 'line', 'binary')  #72 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #72 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #72 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #72 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #72 (line in Coconut source)
    def __eq__(self, other):  #72 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #72 (line in Coconut source)
    def __hash__(self):  #72 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #72 (line in Coconut source)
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
    class _coconut_data_fields_CmdResult(_coconut.NamedTuple("CmdResult", [("name", 'str'), ("get", '_coconut.typing.Callable[[_Finished], _coconut_typevar_A_0]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #85 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #85 (line in Coconut source)
    def __hash__(self):  #85 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #85 (line in Coconut source)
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


class _Params(_coconut.NamedTuple("_Params", [("name", 'str'), ("results", 'T.Tuple[CmdResult[T.Any], ...]'), ("opts", 'T.Tuple[CmdOption, ...]'), ("command", 'T.List[str]')])):  #132 (line in Coconut source)
    """What to run, and what for."""  #138 (line in Coconut source)


    __slots__ = ()  #132 (line in Coconut source)
    _coconut_is_data = True  #132 (line in Coconut source)
    __match_args__ = ('name', 'results', 'opts', 'command')  #132 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #132 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #132 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #132 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #132 (line in Coconut source)
    def __eq__(self, other):  #132 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #132 (line in Coconut source)
    def __hash__(self):  #132 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #132 (line in Coconut source)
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
            _coconut_case_arg_1 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(arg))[0]  #145 (line in Coconut source)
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
                        elif not TYPE_CHECKING and _coconut_match_temp_2 is None:  #144 (line in Coconut source)
                            _coconut_match_check_0 = None  #144 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_1, Nothing, 'Nothing', 0, ())  #144 (line in Coconut source)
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
                        elif not TYPE_CHECKING and _coconut_match_temp_4 is None:  #145 (line in Coconut source)
                            _coconut_match_check_0 = None  #145 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_3, Just, 'Just', 1, ())  #145 (line in Coconut source)
                if _coconut_match_check_0:  #145 (line in Coconut source)
                    arg = _coconut_match_set_name_arg  #145 (line in Coconut source)

                    try:  #145 (line in Coconut source)
                        _coconut_tre_check_0 = _argument is _coconut_recursive_func_0  #145 (line in Coconut source)
                    except _coconut.NameError:  #145 (line in Coconut source)
                        _coconut_tre_check_0 = False  #145 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #145 (line in Coconut source)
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



            if not _coconut_match_check_0:  #141 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _argument', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #141 (line in Coconut source)
            return None  #141 (line in Coconut source)

    _coconut_recursive_func_0 = _argument  #141 (line in Coconut source)



def _params(name: str, results: T.Any, args: T.Tuple[T.Any, ...]) -> _Params:  #152 (line in Coconut source)
    opts, command_line = (  #153 (line in Coconut source)
        (partitionEithers)(  #157 (line in Coconut source)
        (flatten)(  #156 (line in Coconut source)
        (map)(_argument, args))))  #155 (line in Coconut source)
    if not command_line:  #159 (line in Coconut source)
        raise error("Error, no executable or arguments given to Development.Shake.cmd")  #160 (line in Coconut source)
    return _Params(name, _as_results(results), tuple(opts), list(command_line))  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_params)  #152 (line in Coconut source)


def _as_results(results: T.Any) -> T.Tuple[CmdResult[T.Any], ...]:  #164 (line in Coconut source)
    return (results,) if (isinstance)(results, CmdResult) else tuple(results)  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_as_results)  #164 (line in Coconut source)


@_coconut_tco  #168 (line in Coconut source)
def _results_of(results: T.Any, finished: _Finished) -> T.Any:  #168 (line in Coconut source)
    if (isinstance)(results, CmdResult):  #170 (line in Coconut source)
        return _coconut_tail_call_of(results.get)(finished)  #169 (line in Coconut source)
    return tuple((result.get(finished) for result in results))  #171 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_results_of)  #168 (line in Coconut source)


def _shown_command(args: T.List[str]) -> str:  #175 (line in Coconut source)
    return " ".join(  #176 (line in Coconut source)
        (arg  #177 (line in Coconut source)
        if arg and not _re.search(r"[\s\"']" if _os.name == "nt" else r"[\s\"'\\]", arg)  #178 (line in Coconut source)
        else showCommandForUser(arg, [])  #179 (line in Coconut source)
        for arg in args))  #180 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shown_command)  #175 (line in Coconut source)


def _last(tp: type, opts: _coconut.typing.Iterable[CmdOption], default: T.Any) -> T.Any:  #184 (line in Coconut source)
    """What's in the last option of a type."""  #185 (line in Coconut source)
    return (  #186 (line in Coconut source)
        (lambda found: found[-1] if found else default)(  #188 (line in Coconut source)
        [T.cast(T.Any, opt)[0] for opt in opts if (isinstance)(opt, tp)]))  #187 (line in Coconut source)


# In an action:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_last)  #184 (line in Coconut source)


@_coconut_tco  #195 (line in Coconut source)
def _run_action(params: _Params) -> Action[_coconut.typing.Optional[_Finished]]:  #195 (line in Coconut source)
    return _coconut_tail_call_of((bind))(getShakeOptions, (lambda opts: (bind)(getVerbosity, _coconut_partial(_run_with,  #196 (line in Coconut source)
        opts, params._replace(opts=(*opts.shakeCommandOptions, *params.opts))))))  #197 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_action)  #195 (line in Coconut source)


if TYPE_CHECKING:  #201 (line in Coconut source)
    @_coconut_tco  #201 (line in Coconut source)
    def _run_with(opts: ShakeOptions, params: _Params, verbosity: Verbosity) -> Action[_coconut.typing.Optional[_Finished]]:  #201 (line in Coconut source)

        if not params.results and not opts.shakeRunCommands:  #206 (line in Coconut source)
            return pure(None)  #207 (line in Coconut source)
        _coconut_where_cwd_0 = _last(Cwd, params.opts, None)  #217 (line in Coconut source)
        _coconut_where_directory_0 = "" if _coconut_where_cwd_0 is None else f"cd {_coconut_where_cwd_0}; "  #218 (line in Coconut source)
        _coconut_where_name_0 = _last(Traced, params.opts, takeBaseName(  #219 (line in Coconut source)
            params.command[0].split()[0] if Shell() in params.opts else params.command[0]))  #220 (line in Coconut source)
        _coconut_where_act_0 = (  #222 (line in Coconut source)
            traced(_coconut_where_name_0, _run_command(params))  #223 (line in Coconut source)
            if  #224 (line in Coconut source)
            _coconut_where_name_0 else liftAction(_run_command(params)))  #225 (line in Coconut source)


        # Running a command:


        return (seqM)(  #208 (line in Coconut source)
            putVerbose(  #212 (line in Coconut source)
            _coconut_where_directory_0 + _last(UserCommand, params.opts, _shown_command(params.command))), (  #213 (line in Coconut source)
            quietly(_coconut_where_act_0) if verbosity >= Verbose() else _coconut_where_act_0))  #215 (line in Coconut source)

else:  #201 (line in Coconut source)
    @_coconut_tco  #201 (line in Coconut source)
    @_coconut_match_params('0 opts, params, verbosity', {"opts": 'ShakeOptions', "params": '_Params', "verbosity": 'Verbosity', "return": 'Action[_coconut.typing.Optional[_Finished]]'})  #201 (line in Coconut source)
    def _run_with(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #201 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #201 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #201 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #201 (line in Coconut source)
        if not _coconut_match_check_1:  #203 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("opts" not in _coconut_match_kwargs) and ("params" not in _coconut_match_kwargs):  #203 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_args[0]  #203 (line in Coconut source)
                _coconut_match_set_name_params = _coconut_match_args[1]  #203 (line in Coconut source)
                if not _coconut_match_kwargs:  #203 (line in Coconut source)
                    _coconut_match_check_1 = True  #203 (line in Coconut source)
            if _coconut_match_check_1:  #203 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #203 (line in Coconut source)
                params = _coconut_match_set_name_params  #203 (line in Coconut source)
                if not params.results and not opts.shakeRunCommands:  #206 (line in Coconut source)

                    return _coconut_tail_call_of(pure)(None)  #207 (line in Coconut source)
                else:  #206 (line in Coconut source)
                    _coconut_match_check_1 = False  #203 (line in Coconut source)

        if not _coconut_match_check_1:  #208 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("params" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("verbosity" in _coconut_match_kwargs)):  #208 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("params")  #208 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("verbosity")  #208 (line in Coconut source)
                _coconut_match_set_name_params = _coconut_match_temp_7  #208 (line in Coconut source)
                _coconut_match_set_name_verbosity = _coconut_match_temp_8  #208 (line in Coconut source)
                if not _coconut_match_kwargs:  #208 (line in Coconut source)
                    _coconut_match_check_1 = True  #208 (line in Coconut source)
            if _coconut_match_check_1:  #208 (line in Coconut source)
                params = _coconut_match_set_name_params  #208 (line in Coconut source)
                verbosity = _coconut_match_set_name_verbosity  #208 (line in Coconut source)

                _coconut_where_cwd_0 = _last(Cwd, params.opts, None)  #217 (line in Coconut source)
                _coconut_where_directory_0 = "" if _coconut_where_cwd_0 is None else f"cd {_coconut_where_cwd_0}; "  #218 (line in Coconut source)
                _coconut_where_name_0 = _last(Traced, params.opts, takeBaseName(  #219 (line in Coconut source)
                    params.command[0].split()[0] if Shell() in params.opts else params.command[0]))  #220 (line in Coconut source)
                _coconut_where_act_0 = (traced(_coconut_where_name_0, _run_command(params))  #223 (line in Coconut source)
                    if  #224 (line in Coconut source)
                    _coconut_where_name_0 else liftAction(_run_command(params)))  #225 (line in Coconut source)





                return _coconut_tail_call_of((seqM))(  #214 (line in Coconut source)
                    putVerbose(  #212 (line in Coconut source)
                    _coconut_where_directory_0 + _last(UserCommand, params.opts, _shown_command(params.command))), (  #213 (line in Coconut source)
                    quietly(_coconut_where_act_0) if verbosity >= Verbose() else _coconut_where_act_0))  #215 (line in Coconut source)


        if _coconut_match_check_1 is False:  #201 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _run_with', _coconut_match_args, _coconut_match_kwargs)  #201 (line in Coconut source)




def _environment(opts: T.Tuple[CmdOption, ...]) -> _coconut.typing.Optional[T.Dict[str, str]]:  #232 (line in Coconut source)
    if not any(((isinstance)(opt, (Env, AddEnv, RemEnv, AddPath)) for opt in opts)):  #233 (line in Coconut source)
        return None  #234 (line in Coconut source)
    given = [  #235 (line in Coconut source)
        variable for opt in opts if (isinstance)(opt, Env) for variable in opt.variables]  #236 (line in Coconut source)
    removed = {opt.name for opt in opts if (isinstance)(opt, RemEnv)}  #238 (line in Coconut source)
    added = {opt.name: opt.value for opt in opts if (isinstance)(opt, AddEnv)}  #239 (line in Coconut source)
    kept = ({  #240 (line in Coconut source)
            name: value  #242 (line in Coconut source)
            for name, value in (given or _os.environ.items())  #243 (line in Coconut source)
            if name not in removed}  #244 (line in Coconut source)
        | added)  #246 (line in Coconut source)
    paths = [opt for opt in opts if (isinstance)(opt, AddPath)]  #248 (line in Coconut source)
    name = next((  #249 (line in Coconut source)
            name  #251 (line in Coconut source)
            for name in kept  #252 (line in Coconut source)
            if (name.upper() if _os.name == "nt" else name) == "PATH"),  #253 (line in Coconut source)
        "PATH")  #255 (line in Coconut source)
    return kept if not paths else kept | {name: _os.pathsep.join([  #257 (line in Coconut source)
        *(directory for path in reversed(paths) for directory in path.before),  #258 (line in Coconut source)
        *filter(None, [kept.get(name),]),  #259 (line in Coconut source)
        *(directory for path in paths for directory in path.after)])}  #260 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_environment)  #232 (line in Coconut source)


if TYPE_CHECKING:  #264 (line in Coconut source)
    _Sink = _coconut.TypeAliasType("_Sink", '_coconut.typing.Callable[[bytes], T.Any]')  # type: _coconut.typing.TypeAlias  #264 (line in Coconut source)
else:  #264 (line in Coconut source)
    _Sink = _coconut_type_alias('_Sink', '_coconut.typing.Callable[[bytes], T.Any]', _coconut.globals())  #264 (line in Coconut source)



def _echo(stream: T.TextIO, what: bytes) -> None:  #267 (line in Coconut source)
    if hasattr(stream, "buffer"):  #268 (line in Coconut source)
        stream.flush()  #269 (line in Coconut source)
        stream.buffer.write(what)  #270 (line in Coconut source)
    else:  #271 (line in Coconut source)
        stream.write(what.decode("utf-8", "replace"))  #272 (line in Coconut source)
    stream.flush()  #273 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_echo)  #267 (line in Coconut source)


class _Output(_coconut.NamedTuple("_Output", [("echo", '_coconut.typing.Optional[T.TextIO]'), ("files", 'T.Tuple[T.BinaryIO, ...]'), ("buffers", 'T.Tuple[T.List[bytes], ...]')])):  #276 (line in Coconut source)
    """Where something that a command prints goes."""  #281 (line in Coconut source)

    __slots__ = ()  #276 (line in Coconut source)
    _coconut_is_data = True  #276 (line in Coconut source)
    __match_args__ = ('echo', 'files', 'buffers')  #276 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #276 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #276 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #276 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #276 (line in Coconut source)
    def __eq__(self, other):  #276 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #276 (line in Coconut source)
    def __hash__(self):  #276 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #276 (line in Coconut source)
    if not TYPE_CHECKING:  #276 (line in Coconut source)
        echo: _coconut.typing.Optional[T.TextIO]  #276 (line in Coconut source)
        files: T.Tuple[T.BinaryIO, ...]  #276 (line in Coconut source)
        buffers: T.Tuple[T.List[bytes], ...]  #276 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #276 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #276 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #276 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #276 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #276 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (echo, files, buffers,) = _coconut.data_field_getters(3)  #276 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #276 (line in Coconut source)

    def sinks(self) -> T.List[_Sink]:  #283 (line in Coconut source)
        return [*([_coconut_partial(_echo, self.echo),] if self.echo is not None else []),  #284 (line in Coconut source)
            *map(((lambda _coconut_obj: _coconut_obj.write) if TYPE_CHECKING else _coconut.operator.attrgetter("write")), self.files),  #285 (line in Coconut source)
            *map(((lambda _coconut_obj: _coconut_obj.append) if TYPE_CHECKING else _coconut.operator.attrgetter("append")), self.buffers)]  #286 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('echo', 'files', 'buffers'))  #283 (line in Coconut source)

if TYPE_CHECKING:  #290 (line in Coconut source)
    def _output_handle(output: _Output) -> T.Any:  #290 (line in Coconut source)
        # (without copying anything, if possible)
        if _coconut.isinstance(output, _Output) and output.echo is None and _coconut.isinstance(output.files, _coconut.abc.Sequence) and not _coconut.isinstance(output.files, (_coconut.str, _coconut.bytes)) and _coconut.len(output.files) == 0 and _coconut.isinstance(output.buffers, _coconut.abc.Sequence) and not _coconut.isinstance(output.buffers, (_coconut.str, _coconut.bytes)) and _coconut.len(output.buffers) == 0 and _coconut.bool():  #293 (line in Coconut source)
            return _subprocess.DEVNULL  #293 (line in Coconut source)
        if _coconut.isinstance(output, _Output) and output.echo is None and _coconut.isinstance(output.files, _coconut.abc.Sequence) and not _coconut.isinstance(output.files, (_coconut.str, _coconut.bytes)) and _coconut.len(output.files) == 1 and _coconut.isinstance(output.buffers, _coconut.abc.Sequence) and not _coconut.isinstance(output.buffers, (_coconut.str, _coconut.bytes)) and _coconut.len(output.buffers) == 0 and _coconut.bool():  #294 (line in Coconut source)
            file = output.files[0]  # pyright: ignore[reportGeneralTypeIssues]  #294 (line in Coconut source)
            return file  #294 (line in Coconut source)
        if _coconut.isinstance(output, _Output) and _coconut.isinstance(output.files, _coconut.abc.Sequence) and not _coconut.isinstance(output.files, (_coconut.str, _coconut.bytes)) and _coconut.len(output.files) == 0 and _coconut.isinstance(output.buffers, _coconut.abc.Sequence) and not _coconut.isinstance(output.buffers, (_coconut.str, _coconut.bytes)) and _coconut.len(output.buffers) == 0 and _coconut.bool():  #295 (line in Coconut source)
            echo = output.echo  #295 (line in Coconut source)
            if echo is not None:  #295 (line in Coconut source)
                return None  #295 (line in Coconut source)
        return _subprocess.PIPE  #296 (line in Coconut source)


else:  #290 (line in Coconut source)
    @_coconut_match_params('1 output', {"output": '_Output', "return": 'T.Any'})  #290 (line in Coconut source)
    def _output_handle(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #290 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #290 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #290 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #290 (line in Coconut source)
        if not _coconut_match_check_2:  #293 (line in Coconut source)
            if _coconut_match_args_len == 1:  #293 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #293 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, _Output):  #293 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_temp_9 if _coconut_type(_coconut_match_temp_9) is _Output and _coconut.len(_coconut_match_temp_9) == 3 else _coconut_match_data_fields(_coconut_match_temp_9, _Output, '_Output', 3)  #293 (line in Coconut source)
                    if (_coconut_match_temp_10 is not None) and (_coconut_match_temp_10[0] is None):  #293 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_temp_10[1]  #293 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_match_temp_10[2]  #293 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list) or _coconut.isinstance(_coconut_match_temp_11, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_11) == 0) and ((_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list) or _coconut.isinstance(_coconut_match_temp_12, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_12) == 0):  #293 (line in Coconut source)
                            if not _coconut_match_kwargs:  #293 (line in Coconut source)
                                _coconut_match_check_2 = True  #293 (line in Coconut source)
            if _coconut_match_check_2:  #293 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_11, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_12, _coconut.str_like_types)):  #293 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_Output(None, (), ()))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #293 (line in Coconut source)

                return _subprocess.DEVNULL  #293 (line in Coconut source)

        if not _coconut_match_check_2:  #294 (line in Coconut source)
            if not TYPE_CHECKING:  #294 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], _Output)) if _coconut_match_args_len == 1 else False  #294 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #294 (line in Coconut source)
                if _coconut_match_args_len == 1:  #294 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[0]  #294 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_13, _Output):  #294 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_temp_13 if _coconut_type(_coconut_match_temp_13) is _Output and _coconut.len(_coconut_match_temp_13) == 3 else _coconut_match_data_fields(_coconut_match_temp_13, _Output, '_Output', 3)  #294 (line in Coconut source)
                        if (_coconut_match_temp_14 is not None) and (_coconut_match_temp_14[0] is None):  #294 (line in Coconut source)
                            _coconut_match_temp_15 = _coconut_match_temp_14[1]  #294 (line in Coconut source)
                            _coconut_match_temp_16 = _coconut_match_temp_14[2]  #294 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list) or _coconut.isinstance(_coconut_match_temp_15, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_15) == 1) and ((_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list) or _coconut.isinstance(_coconut_match_temp_16, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_16) == 0):  #294 (line in Coconut source)
                                _coconut_match_set_name_file = _coconut_match_temp_15[0]  #294 (line in Coconut source)
                                if not _coconut_match_kwargs:  #294 (line in Coconut source)
                                    _coconut_match_check_2 = True  #294 (line in Coconut source)
                if _coconut_match_check_2:  #294 (line in Coconut source)
                    file = _coconut_match_set_name_file  #294 (line in Coconut source)
                    if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_15, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_16, _coconut.str_like_types)):  #294 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_Output(None, (file,), ()))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #294 (line in Coconut source)

                    return file  #294 (line in Coconut source)

        if not _coconut_match_check_2:  #295 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #295 (line in Coconut source)
                if _coconut_match_args_len == 1:  #295 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[0]  #295 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_17, _Output):  #295 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_temp_17 if _coconut_type(_coconut_match_temp_17) is _Output and _coconut.len(_coconut_match_temp_17) == 3 else _coconut_match_data_fields(_coconut_match_temp_17, _Output, '_Output', 3)  #295 (line in Coconut source)
                        if _coconut_match_temp_18 is not None:  #295 (line in Coconut source)
                            _coconut_match_set_name_echo = _coconut_match_temp_18[0]  #295 (line in Coconut source)
                            _coconut_match_temp_19 = _coconut_match_temp_18[1]  #295 (line in Coconut source)
                            _coconut_match_temp_20 = _coconut_match_temp_18[2]  #295 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_19, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_19, _coconut.list) or _coconut.isinstance(_coconut_match_temp_19, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_19) == 0) and ((_coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_20, _coconut.list) or _coconut.isinstance(_coconut_match_temp_20, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_20) == 0):  #295 (line in Coconut source)
                                if not _coconut_match_kwargs:  #295 (line in Coconut source)
                                    _coconut_match_check_2 = True  #295 (line in Coconut source)
                if _coconut_match_check_2:  #295 (line in Coconut source)
                    echo = _coconut_match_set_name_echo  #295 (line in Coconut source)
                    if echo is not None:  #295 (line in Coconut source)
                        if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_19, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_19, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_19, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_20, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_20, _coconut.str_like_types)):  #295 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_Output(echo, (), ()) if echo is not None)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #295 (line in Coconut source)

                        return None  #295 (line in Coconut source)
                    else:  #295 (line in Coconut source)
                        _coconut_match_check_2 = False  #295 (line in Coconut source)

        if not _coconut_match_check_2:  #296 (line in Coconut source)
            if _coconut_match_args_len == 1:  #296 (line in Coconut source)
                if not _coconut_match_kwargs:  #296 (line in Coconut source)
                    _coconut_match_check_2 = True  #296 (line in Coconut source)
            if _coconut_match_check_2:  #296 (line in Coconut source)

                return _subprocess.PIPE  #296 (line in Coconut source)



        if _coconut_match_check_2 is False:  #290 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _output_handle', _coconut_match_args, _coconut_match_kwargs)  #290 (line in Coconut source)




if TYPE_CHECKING:  #299 (line in Coconut source)
    @_coconut_tco  #299 (line in Coconut source)
    def _input_handle(opts: _coconut.typing.Sequence[CmdOption]) -> T.Any:  #299 (line in Coconut source)

        _coconut_case_fields_2 = _coconut_match_fields(None, FileStdin, 'FileStdin', 1)  # type: _coconut_matched_fields  #302 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((opts,)))  #301 (line in Coconut source)
        if _coconut.isinstance(opts, _coconut.abc.Sequence) and not _coconut.isinstance(opts, (_coconut.str, _coconut.bytes)) and _coconut.len(opts) == 0:  #301 (line in Coconut source)
            return _subprocess.DEVNULL  #301 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((opts,)))  #302 (line in Coconut source)
        if _coconut.isinstance(opts, _coconut.abc.Sequence) and not _coconut.isinstance(opts, (_coconut.str, _coconut.bytes)) and _coconut.len(opts) == 1 and _coconut.bool():  #302 (line in Coconut source)
            _coconut_case_item_0 = opts[0]  # pyright: ignore[reportGeneralTypeIssues]  #302 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, FileStdin)  #302 (line in Coconut source)
            path = _coconut.data_fields_tuple(_coconut.fields_of(FileStdin)(_coconut_case_item_0))[0]  #302 (line in Coconut source)
            return open(path, "rb")  #302 (line in Coconut source)
        if all((opt == InheritStdin() for opt in opts)):  #303 (line in Coconut source)
            return None  #303 (line in Coconut source)
        return _subprocess.PIPE  #304 (line in Coconut source)


else:  #299 (line in Coconut source)
    @_coconut_tco  #299 (line in Coconut source)
    @_coconut_match_params('0 opts', {"opts": '_coconut.typing.Sequence[CmdOption]', "return": 'T.Any'})  #299 (line in Coconut source)
    def _input_handle(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #299 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #299 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #299 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #299 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #299 (line in Coconut source)
        if not _coconut_match_check_3:  #301 (line in Coconut source)
            if _coconut_match_args_len == 1:  #301 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0]  #301 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list) or _coconut.isinstance(_coconut_match_temp_21, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_21) == 0):  #301 (line in Coconut source)
                    if not _coconut_match_kwargs:  #301 (line in Coconut source)
                        _coconut_match_check_3 = True  #301 (line in Coconut source)
            if _coconut_match_check_3:  #301 (line in Coconut source)
                if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_21, _coconut.str_like_types)):  #301 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #301 (line in Coconut source)

                return _subprocess.DEVNULL  #301 (line in Coconut source)

        if not _coconut_match_check_3:  #302 (line in Coconut source)
            if _coconut_match_args_len == 1:  #302 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0]  #302 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_22, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_22, _coconut.list) or _coconut.isinstance(_coconut_match_temp_22, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_22) == 1):  #302 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_temp_22[0]  #302 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_23, FileStdin):  #302 (line in Coconut source)
                        _coconut_match_temp_24 = _coconut_match_fields(_coconut_match_temp_23, FileStdin, 'FileStdin', 1)  # type: _coconut_matched_fields  #302 (line in Coconut source)
                        if _coconut_match_temp_24 is not None:  #302 (line in Coconut source)
                            _coconut_match_set_name_path = _coconut_match_temp_24[0]  #302 (line in Coconut source)
                            if not _coconut_match_kwargs:  #302 (line in Coconut source)
                                _coconut_match_check_3 = True  #302 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_24 is None:  #302 (line in Coconut source)
                            _coconut_match_check_3 = None  #302 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_23, FileStdin, 'FileStdin', 1, ())  #302 (line in Coconut source)
            if _coconut_match_check_3:  #302 (line in Coconut source)
                path = _coconut_match_set_name_path  #302 (line in Coconut source)
                if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_22, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_22, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_22, _coconut.str_like_types)):  #302 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([FileStdin(path)])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #302 (line in Coconut source)

                return _coconut_tail_call_of(open)(path, "rb")  #302 (line in Coconut source)

        if not _coconut_match_check_3:  #303 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #303 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("opts" in _coconut_match_kwargs)):  #303 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("opts")  #303 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_temp_25  #303 (line in Coconut source)
                if not _coconut_match_kwargs:  #303 (line in Coconut source)
                    _coconut_match_check_3 = True  #303 (line in Coconut source)
            if _coconut_match_check_3:  #303 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #303 (line in Coconut source)
                if all((opt == InheritStdin() for opt in opts)):  #303 (line in Coconut source)

                    return None  #303 (line in Coconut source)
                else:  #303 (line in Coconut source)
                    _coconut_match_check_3 = False  #303 (line in Coconut source)

        if not _coconut_match_check_3:  #304 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #304 (line in Coconut source)
            if _coconut_match_args_len == 1:  #304 (line in Coconut source)
                if not _coconut_match_kwargs:  #304 (line in Coconut source)
                    _coconut_match_check_3 = True  #304 (line in Coconut source)
            if _coconut_match_check_3:  #304 (line in Coconut source)

                return _subprocess.PIPE  #304 (line in Coconut source)



        if not _coconut_match_check_3:  #299 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _input_handle', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_1)  #299 (line in Coconut source)




if TYPE_CHECKING:  #307 (line in Coconut source)
    @_coconut_tco  #307 (line in Coconut source)
    def _input_bytes(opt: CmdOption) -> bytes:  #307 (line in Coconut source)

        _coconut_case_fields_3 = _coconut_match_fields(None, Stdin, 'Stdin', 1)  # type: _coconut_matched_fields  #309 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, StdinBS, 'StdinBS', 1)  # type: _coconut_matched_fields  #310 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, FileStdin, 'FileStdin', 1)  # type: _coconut_matched_fields  #311 (line in Coconut source)
        if _coconut.isinstance(opt, Stdin):  #309 (line in Coconut source)
            text = _coconut.data_fields_tuple(_coconut.fields_of(Stdin)(opt))[0]  #309 (line in Coconut source)
            return text.encode("utf-8", "surrogateescape")  #309 (line in Coconut source)
        if _coconut.isinstance(opt, StdinBS):  #310 (line in Coconut source)
            data_ = _coconut.data_fields_tuple(_coconut.fields_of(StdinBS)(opt))[0]  #310 (line in Coconut source)
            return data_  #310 (line in Coconut source)
        if _coconut.isinstance(opt, FileStdin):  #311 (line in Coconut source)
            path = _coconut.data_fields_tuple(_coconut.fields_of(FileStdin)(opt))[0]  #311 (line in Coconut source)
            with open(path, "rb") as file:  #312 (line in Coconut source)
                return file.read()  #313 (line in Coconut source)

            return None  #311 (line in Coconut source)
        return b""  #314 (line in Coconut source)


else:  #307 (line in Coconut source)
    @_coconut_tco  #307 (line in Coconut source)
    @_coconut_match_params('1 opt', {"opt": 'CmdOption', "return": 'bytes'})  #307 (line in Coconut source)
    def _input_bytes(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #307 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #307 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #307 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #307 (line in Coconut source)
        if not _coconut_match_check_4:  #309 (line in Coconut source)
            if _coconut_match_args_len == 1:  #309 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0]  #309 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_26, Stdin):  #309 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_fields(_coconut_match_temp_26, Stdin, 'Stdin', 1)  # type: _coconut_matched_fields  #309 (line in Coconut source)
                    if _coconut_match_temp_27 is not None:  #309 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_27[0]  #309 (line in Coconut source)
                        if not _coconut_match_kwargs:  #309 (line in Coconut source)
                            _coconut_match_check_4 = True  #309 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_27 is None:  #309 (line in Coconut source)
                        _coconut_match_check_4 = None  #309 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_26, Stdin, 'Stdin', 1, ())  #309 (line in Coconut source)
            if _coconut_match_check_4:  #309 (line in Coconut source)
                text = _coconut_match_set_name_text  #309 (line in Coconut source)

                return _coconut_tail_call_of(text.encode)("utf-8", "surrogateescape")  #309 (line in Coconut source)

        if not _coconut_match_check_4:  #310 (line in Coconut source)
            if _coconut_match_args_len == 1:  #310 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0]  #310 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_28, StdinBS):  #310 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_fields(_coconut_match_temp_28, StdinBS, 'StdinBS', 1)  # type: _coconut_matched_fields  #310 (line in Coconut source)
                    if _coconut_match_temp_29 is not None:  #310 (line in Coconut source)
                        _coconut_match_set_name_data_ = _coconut_match_temp_29[0]  #310 (line in Coconut source)
                        if not _coconut_match_kwargs:  #310 (line in Coconut source)
                            _coconut_match_check_4 = True  #310 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_29 is None:  #310 (line in Coconut source)
                        _coconut_match_check_4 = None  #310 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_28, StdinBS, 'StdinBS', 1, ())  #310 (line in Coconut source)
            if _coconut_match_check_4:  #310 (line in Coconut source)
                data_ = _coconut_match_set_name_data_  #310 (line in Coconut source)

                return data_  #310 (line in Coconut source)

        if not _coconut_match_check_4:  #311 (line in Coconut source)
            if _coconut_match_args_len == 1:  #311 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0]  #311 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_30, FileStdin):  #311 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_fields(_coconut_match_temp_30, FileStdin, 'FileStdin', 1)  # type: _coconut_matched_fields  #311 (line in Coconut source)
                    if _coconut_match_temp_31 is not None:  #311 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_31[0]  #311 (line in Coconut source)
                        if not _coconut_match_kwargs:  #311 (line in Coconut source)
                            _coconut_match_check_4 = True  #311 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_31 is None:  #311 (line in Coconut source)
                        _coconut_match_check_4 = None  #311 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_30, FileStdin, 'FileStdin', 1, ())  #311 (line in Coconut source)
            if _coconut_match_check_4:  #311 (line in Coconut source)
                path = _coconut_match_set_name_path  #311 (line in Coconut source)

                with open(path, "rb") as file:  #312 (line in Coconut source)
                    return file.read()  #313 (line in Coconut source)

        if not _coconut_match_check_4:  #314 (line in Coconut source)
            if _coconut_match_args_len == 1:  #314 (line in Coconut source)
                if not _coconut_match_kwargs:  #314 (line in Coconut source)
                    _coconut_match_check_4 = True  #314 (line in Coconut source)
            if _coconut_match_check_4:  #314 (line in Coconut source)

                return b""  #314 (line in Coconut source)



        if not _coconut_match_check_4:  #307 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _input_bytes', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_4 is None and _coconut_match_left_out_2)  #307 (line in Coconut source)




# what to do in other threads
# what it has printed: to its output, to its error output, to either, and
#  what to say if it fails
class _Running(_coconut.NamedTuple("_Running", [("popen", '_subprocess.Popen[bytes]'), ("pumps", 'T.List[_coconut.typing.Callable[[], None]]'), ("files", 'T.List[T.BinaryIO]'), ("start", 'float'), ("out", 'T.List[bytes]'), ("err", 'T.List[bytes]'), ("both", 'T.List[bytes]'), ("kept", 'T.List[bytes]')])):  #317 (line in Coconut source)
    """A command that's running."""  #330 (line in Coconut source)


    __slots__ = ()  #317 (line in Coconut source)
    _coconut_is_data = True  #317 (line in Coconut source)
    __match_args__ = ('popen', 'pumps', 'files', 'start', 'out', 'err', 'both', 'kept')  #317 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #317 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #317 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #317 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #317 (line in Coconut source)
    def __eq__(self, other):  #317 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #317 (line in Coconut source)
    def __hash__(self):  #317 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #317 (line in Coconut source)
    if not TYPE_CHECKING:  #317 (line in Coconut source)
        popen: _subprocess.Popen[bytes]  #317 (line in Coconut source)
        pumps: T.List[_coconut.typing.Callable[[], None]]  #317 (line in Coconut source)
        files: T.List[T.BinaryIO]  #317 (line in Coconut source)
        start: float  #317 (line in Coconut source)
        out: T.List[bytes]  #317 (line in Coconut source)
        err: T.List[bytes]  #317 (line in Coconut source)
        both: T.List[bytes]  #317 (line in Coconut source)
        kept: T.List[bytes]  #317 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #317 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #317 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #317 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #317 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #317 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (popen, pumps, files, start, out, err, both, kept,) = _coconut.data_field_getters(8)  #317 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #317 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('popen', 'pumps', 'files', 'start', 'out', 'err', 'both', 'kept'))  #317 (line in Coconut source)

def _pump(pipe: T.IO[bytes], sinks: T.List[_Sink]) -> None:  #333 (line in Coconut source)
    with pipe:  #334 (line in Coconut source)
        consume(  #335 (line in Coconut source)
            (sink(chunk)  #336 (line in Coconut source)
            for chunk in iter((lambda: pipe.read(1 << 16)), b"")  #337 (line in Coconut source)
            for sink in sinks))  #338 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pump)  #333 (line in Coconut source)


def _feed(pipe: T.IO[bytes], opts: _coconut.typing.Sequence[CmdOption]) -> None:  #342 (line in Coconut source)
    try:  #343 (line in Coconut source)
        with pipe:  #344 (line in Coconut source)
            consume(map(_coconut_base_compose(_input_bytes, (pipe.write, 0, False)), opts))  #345 (line in Coconut source)
    except BrokenPipeError:  #346 (line in Coconut source)
        # (it didn't want all of its input)
        return  #348 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_feed)  #342 (line in Coconut source)


def _command_line(params: _Params) -> T.List[str]:  #351 (line in Coconut source)
    return ([_os.environ.get("COMSPEC", "cmd.exe"), "/d/q/c"] if _os.name == "nt" else ["/bin/sh", "-c"]) + [  #352 (line in Coconut source)
        " ".join(params.command),  #353 (line in Coconut source)
        ] if Shell() in params.opts else params.command  #354 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_command_line)  #351 (line in Coconut source)


_output_results = {"Stdout", "StdoutTrim", "StdoutBS"}  #357 (line in Coconut source)
_error_results = {"Stderr", "StderrBS"}  #358 (line in Coconut source)
_both_results = {"Stdouterr", "StdouterrBS"}  #359 (line in Coconut source)


def _start(params: _Params) -> _Running:  #362 (line in Coconut source)
    opts = params.opts  #363 (line in Coconut source)
    wanted = {result.name for result in params.results}  #364 (line in Coconut source)
    in_background = "Process" in wanted  #365 (line in Coconut source)
    inputs = [  #366 (line in Coconut source)
        opt for opt in opts if (isinstance)(opt, (Stdin, StdinBS, FileStdin, InheritStdin))]  #367 (line in Coconut source)
    out_paths = [opt.path for opt in opts if (isinstance)(opt, FileStdout)]  #369 (line in Coconut source)
    err_paths = [opt.path for opt in opts if (isinstance)(opt, FileStderr)]  #370 (line in Coconut source)
    files = {  #371 (line in Coconut source)
        path: open(path, "wb", buffering=0)  #372 (line in Coconut source)
        for path in dict.fromkeys(out_paths + err_paths)}  #373 (line in Coconut source)
    out: T.List[bytes] = []  #375 (line in Coconut source)
    err: T.List[bytes] = []  #376 (line in Coconut source)
    both: T.List[bytes] = []  #377 (line in Coconut source)
    kept: T.List[bytes] = []  #378 (line in Coconut source)

    def output(  #380 (line in Coconut source)
        own: T.Set[str],  #381 (line in Coconut source)
        stream: T.TextIO,  #382 (line in Coconut source)
        paths: T.List[str],  #383 (line in Coconut source)
        echo: type,  #384 (line in Coconut source)
        keep: bool,  #385 (line in Coconut source)
        buffer: T.List[bytes]):  #386 (line in Coconut source)
        return _Output(  #387 (line in Coconut source)
            stream if _last(  #388 (line in Coconut source)
                echo, opts, not (own | _both_results) & wanted and not paths  #389 (line in Coconut source)
            ) else None,  #390 (line in Coconut source)
            tuple((files[path] for path in dict.fromkeys(paths))), (  #391 (line in Coconut source)
                *([buffer,] if own & wanted else []),  #393 (line in Coconut source)
                *([both,] if _both_results & wanted else []),  #394 (line in Coconut source)
                *([kept,] if keep else [])))  #395 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(output, None, lambda: {"T": lambda: T, "str": lambda: str,  #380 (line in Coconut source)
        "type": lambda: type,  #384 (line in Coconut source)
        "bool": lambda: bool,  #385 (line in Coconut source)
        "bytes": lambda: bytes})  #386 (line in Coconut source)


    out_to = output(  #399 (line in Coconut source)
        _output_results,  #400 (line in Coconut source)
        _sys.stdout,  #401 (line in Coconut source)
        out_paths,  #402 (line in Coconut source)
        EchoStdout,  #403 (line in Coconut source)
        _last(WithStdout, opts, False) and not in_background,  #404 (line in Coconut source)
        out)  #405 (line in Coconut source)
    err_to = output(  #407 (line in Coconut source)
        _error_results,  #408 (line in Coconut source)
        _sys.stderr,  #409 (line in Coconut source)
        err_paths,  #410 (line in Coconut source)
        EchoStderr,  #411 (line in Coconut source)
        _last(WithStderr, opts, True) and not in_background,  #412 (line in Coconut source)
        err)  #413 (line in Coconut source)
    directories = [opt.directory for opt in opts if (isinstance)(opt, Cwd)]  #415 (line in Coconut source)
    popen: _subprocess.Popen[bytes] = T.cast(T.Any, _subprocess.Popen)(  #416 (line in Coconut source)
        _command_line(params),  #417 (line in Coconut source)
        cwd=_os.path.join(*directories) if directories else None,  #418 (line in Coconut source)
        env=_environment(opts),  #419 (line in Coconut source)
        stdin=_input_handle(inputs),  #420 (line in Coconut source)
        stdout=_output_handle(out_to),  #421 (line in Coconut source)
        stderr=_output_handle(err_to),  #422 (line in Coconut source)
        bufsize=0,  #423 (line in Coconut source)
        close_fds=CloseFileHandles() in opts,  #424 (line in Coconut source)
        **(_new_group() if NoProcessGroup() not in opts else {}))  #425 (line in Coconut source)
    return _Running(  #427 (line in Coconut source)
        popen, [*(  #428 (line in Coconut source)
                [lambda: _feed(T.cast(T.Any, popen.stdin), inputs),]  #431 (line in Coconut source)
                if popen.stdin is not None  #432 (line in Coconut source)
                else []), *(  #433 (line in Coconut source)
                [lambda: _pump(T.cast(T.Any, popen.stdout), out_to.sinks()),]  #436 (line in Coconut source)
                if popen.stdout is not None  #437 (line in Coconut source)
                else []), *(  #438 (line in Coconut source)
                [lambda: _pump(T.cast(T.Any, popen.stderr), err_to.sinks()),]  #441 (line in Coconut source)
                if popen.stderr is not None  #442 (line in Coconut source)
                else [])],  #443 (line in Coconut source)
        list(files.values()),  #446 (line in Coconut source)
        _time.monotonic(),  #447 (line in Coconut source)
        out,  #448 (line in Coconut source)
        err,  #449 (line in Coconut source)
        both,  #450 (line in Coconut source)
        kept)  #451 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_start)  #362 (line in Coconut source)


def _signal_group(popen: _subprocess.Popen[bytes], sig: int) -> None:  #455 (line in Coconut source)
    try:  #456 (line in Coconut source)
        _os.killpg(popen.pid, sig)  #457 (line in Coconut source)
    except (ProcessLookupError, PermissionError):  #458 (line in Coconut source)
        # (they have all ended)
        return  #460 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_signal_group)  #455 (line in Coconut source)


def _ends_within(popen: _subprocess.Popen[bytes], seconds: float) -> bool:  #463 (line in Coconut source)
    try:  #464 (line in Coconut source)
        popen.wait(seconds)  #465 (line in Coconut source)
        return True  #466 (line in Coconut source)
    except _subprocess.TimeoutExpired:  #467 (line in Coconut source)
        return False  #468 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ends_within)  #463 (line in Coconut source)


def _abort(params: _Params, popen: _subprocess.Popen[bytes]) -> (_coconut.typing.Tuple[()]):  #471 (line in Coconut source)
    """Stops a command, and what it started, which get some time to end by themselves."""  #472 (line in Coconut source)
    in_group = _os.name != "nt" and NoProcessGroup() not in params.opts  #473 (line in Coconut source)
    if in_group:  #474 (line in Coconut source)
        _signal_group(popen, _signal.SIGINT)  #475 (line in Coconut source)
    if not (in_group and _ends_within(popen, 3)):  #476 (line in Coconut source)
        popen.terminate()  #477 (line in Coconut source)
    if not _ends_within(popen, 3):  #478 (line in Coconut source)
        popen.kill()  #479 (line in Coconut source)
    if in_group:  #480 (line in Coconut source)
        _signal_group(popen, _signal.SIGKILL)  #481 (line in Coconut source)
    return ()  #482 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_abort)  #471 (line in Coconut source)


def _close_all(files: T.List[T.BinaryIO]) -> (_coconut.typing.Tuple[()]):  #485 (line in Coconut source)
    return ((lambda _: ())(consume(map(((lambda _coconut_obj: _coconut_obj.close()) if TYPE_CHECKING else _coconut.operator.methodcaller("close")), files))))  #486 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_close_all)  #485 (line in Coconut source)


@_coconut_tco  #490 (line in Coconut source)
def _run_command(params: _Params) -> IO[_Finished]:  #490 (line in Coconut source)
    return _coconut_tail_call_of(mask(lambda restore: IO(lambda: _start(params)).__bind__(  #491 (line in Coconut source)
        lambda running: (onException)(restore(_go_on(params, running)), IO(  #492 (line in Coconut source)
            lambda: _abort(params, running.popen)))  #493 (line in Coconut source)
        )).__bind__)(lambda finished: _check(params, finished[0], finished[1]))  #495 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_command)  #490 (line in Coconut source)


@do  #498 (line in Coconut source)
async def _go_on(params: _Params, running: _Running) -> IO[(_coconut.typing.Tuple[_Finished, T.List[bytes]])]:  #499 (line in Coconut source)
    pumps = await mapM((lambda pump: async_(IO(pump))), running.pumps)  #500 (line in Coconut source)
    done = (finally_)(mapM_(wait, pumps), IO(lambda: _close_all(running.files)))  #501 (line in Coconut source)
    if Process in params.results:  #502 (line in Coconut source)
        await async_(done)  #503 (line in Coconut source)
        return pure((_finished(params, running, ExitSuccess()), []))  #504 (line in Coconut source)
    # (a thread that waits for a process can't be interrupted, but this one can)
    process = await async_(IO(running.popen.wait))  #506 (line in Coconut source)
    seconds = _last(Timeout, params.opts, None)  #507 (line in Coconut source)
    stop = (  #508 (line in Coconut source)
        pure(())  #509 (line in Coconut source)
        if seconds is None  #510 (line in Coconut source)
        else (seqM)(sleep(seconds), IO(lambda: _abort(params, running.popen))))  #511 (line in Coconut source)
    code = await withAsync(stop, lambda _: (seqM)(done, wait(process)))  #513 (line in Coconut source)
    return pure((  #514 (line in Coconut source)
            _finished(params, running, ExitFailure(code) if code else ExitSuccess()),  #516 (line in Coconut source)
            running.kept))  #517 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_go_on)  #498 (line in Coconut source)


def _finished(  #522 (line in Coconut source)
    params: _Params,  #523 (line in Coconut source)
    running: _Running,  #524 (line in Coconut source)
    code: ExitCode) -> _Finished:  #525 (line in Coconut source)
    return _Finished(  #526 (line in Coconut source)
        running.popen,  #527 (line in Coconut source)
        code,  #528 (line in Coconut source)
        b"".join(running.out),  #529 (line in Coconut source)
        b"".join(running.err),  #530 (line in Coconut source)
        b"".join(running.both),  #531 (line in Coconut source)
        _time.monotonic() - running.start,  #532 (line in Coconut source)
        _last(UserCommand, params.opts, _shown_command(params.command)),  #533 (line in Coconut source)
        BinaryPipes() in params.opts)  #534 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_finished)  #522 (line in Coconut source)


@_coconut_tco  #538 (line in Coconut source)
def _check(params: _Params, finished: _Finished, kept: T.List[bytes]) -> IO[_Finished]:  #538 (line in Coconut source)
    if finished.code == ExitSuccess() or Exit in params.results:  #540 (line in Coconut source)
        return _coconut_tail_call_of(pure)(finished)  #540 (line in Coconut source)
    return _coconut_tail_call_of(throwIO)(OSError(_failure(params, finished, kept)))  #541 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check)  #538 (line in Coconut source)


def _failure(params: _Params, finished: _Finished, kept: T.List[bytes]) -> str:  #545 (line in Coconut source)
    actual = _shown_command(_command_line(params))  #546 (line in Coconut source)
    directories = [opt.directory for opt in params.opts if (isinstance)(opt, Cwd)]  #547 (line in Coconut source)
    captured = (  #548 (line in Coconut source)
        (["Stderr",] if _last(WithStderr, params.opts, True) else [])  #549 (line in Coconut source)
        + (["Stdout",] if _last(WithStdout, params.opts, False) else []))  #550 (line in Coconut source)
    text = b"".join(kept).decode("utf-8", "replace").lstrip("\n")  #552 (line in Coconut source)
    return "\n".join([  #553 (line in Coconut source)
        f"Development.Shake.{params.name}, system command failed",  #554 (line in Coconut source)
        f"Command line: {actual}", *(  #555 (line in Coconut source)
            [f"Original command line: {finished.line}",]  #557 (line in Coconut source)
            if finished.line != actual  #558 (line in Coconut source)
            else []), *(  #559 (line in Coconut source)
            [f"Current directory: {_os.path.realpath(_os.path.join(*directories))}",]  #562 (line in Coconut source)
            if directories  #563 (line in Coconut source)
            else []),  #564 (line in Coconut source)
        f"Exit code: {T.cast(T.Any, finished.code).code}",  #566 (line in Coconut source)
        "Stderr not captured because WithStderr False was used" if not captured  #567 (line in Coconut source)
        else f"{' and '.join(captured)} {('was' if len(captured) == 1 else 'were')} empty" if not text  #568 (line in Coconut source)
        else f"{' and '.join(captured)}:\n{text}"])  #569 (line in Coconut source)


# What's exported:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_failure)  #545 (line in Coconut source)


if TYPE_CHECKING:  #576 (line in Coconut source)
    _coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #576 (line in Coconut source)
    _coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #576 (line in Coconut source)
    _coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #576 (line in Coconut source)
    _coconut_typevar_D_0 = _coconut.typing.TypeVar("_coconut_typevar_D_0", infer_variance=True)  #576 (line in Coconut source)
    @_coconut.typing.overload  #576 (line in Coconut source)
    @_coconut_tco  #576 (line in Coconut source)
    def cmd(results: CmdResult[_coconut_typevar_A_1], *args: T.Any) -> Action[_coconut_typevar_A_1]:  #576 (line in Coconut source)
        """
    cmd :: CmdArguments args => args :-> Action r
    -- runs a command, and gives what its first argument asks for: something
    --  like Stdout or Exit, or a tuple of them. The other arguments are
    --  strings, which are split into words; lists of strings, which aren't;
    --  CmdOptions; and Maybes of any of those.
    """  #576 (line in Coconut source)

        return (fmap)(  #594 (line in Coconut source)
            _coconut_partial(_results_of, results),  #595 (line in Coconut source)
            _run_action(_params("cmd", results, args)))  #594 (line in Coconut source)


    @_coconut.typing.overload  #576 (line in Coconut source)
    @_coconut_tco  #576 (line in Coconut source)
    def cmd(results: (_coconut.typing.Tuple[CmdResult[_coconut_typevar_A_1], CmdResult[_coconut_typevar_B_0]]), *args: T.Any) -> Action[(_coconut.typing.Tuple[_coconut_typevar_A_1, _coconut_typevar_B_0])]:  #576 (line in Coconut source)
        """
    cmd :: CmdArguments args => args :-> Action r
    -- runs a command, and gives what its first argument asks for: something
    --  like Stdout or Exit, or a tuple of them. The other arguments are
    --  strings, which are split into words; lists of strings, which aren't;
    --  CmdOptions; and Maybes of any of those.
    """  #576 (line in Coconut source)

        return (fmap)(  #594 (line in Coconut source)
            _coconut_partial(_results_of, results),  #595 (line in Coconut source)
            _run_action(_params("cmd", results, args)))  #594 (line in Coconut source)


    @_coconut.typing.overload  #576 (line in Coconut source)
    @_coconut_tco  #576 (line in Coconut source)
    def cmd(results: (_coconut.typing.Tuple[CmdResult[_coconut_typevar_A_1], CmdResult[_coconut_typevar_B_0], CmdResult[_coconut_typevar_C_0]]), *args: T.Any) -> Action[(_coconut.typing.Tuple[_coconut_typevar_A_1, _coconut_typevar_B_0, _coconut_typevar_C_0])]:  #576 (line in Coconut source)
        """
    cmd :: CmdArguments args => args :-> Action r
    -- runs a command, and gives what its first argument asks for: something
    --  like Stdout or Exit, or a tuple of them. The other arguments are
    --  strings, which are split into words; lists of strings, which aren't;
    --  CmdOptions; and Maybes of any of those.
    """  #576 (line in Coconut source)

        return (fmap)(  #594 (line in Coconut source)
            _coconut_partial(_results_of, results),  #595 (line in Coconut source)
            _run_action(_params("cmd", results, args)))  #594 (line in Coconut source)


    @_coconut.typing.overload  #576 (line in Coconut source)
    @_coconut_tco  #576 (line in Coconut source)
    def cmd(results: (_coconut.typing.Tuple[CmdResult[_coconut_typevar_A_1], CmdResult[_coconut_typevar_B_0], CmdResult[_coconut_typevar_C_0], CmdResult[_coconut_typevar_D_0]]), *args: T.Any) -> Action[(_coconut.typing.Tuple[_coconut_typevar_A_1, _coconut_typevar_B_0, _coconut_typevar_C_0, _coconut_typevar_D_0])]:  #576 (line in Coconut source)
        """
    cmd :: CmdArguments args => args :-> Action r
    -- runs a command, and gives what its first argument asks for: something
    --  like Stdout or Exit, or a tuple of them. The other arguments are
    --  strings, which are split into words; lists of strings, which aren't;
    --  CmdOptions; and Maybes of any of those.
    """  #576 (line in Coconut source)

        return (fmap)(  #594 (line in Coconut source)
            _coconut_partial(_results_of, results),  #595 (line in Coconut source)
            _run_action(_params("cmd", results, args)))  #594 (line in Coconut source)


    @_coconut_tco  #576 (line in Coconut source)
    def cmd(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #576 (line in Coconut source)
        """
    cmd :: CmdArguments args => args :-> Action r
    -- runs a command, and gives what its first argument asks for: something
    --  like Stdout or Exit, or a tuple of them. The other arguments are
    --  strings, which are split into words; lists of strings, which aren't;
    --  CmdOptions; and Maybes of any of those.
    """  #576 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #576 (line in Coconut source)
else:  #576 (line in Coconut source)
    @_coconut_tco  #576 (line in Coconut source)
    @_coconut_match_params('0 results, *args')  #576 (line in Coconut source)
    def cmd(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #576 (line in Coconut source)
        """
    cmd :: CmdArguments args => args :-> Action r
    -- runs a command, and gives what its first argument asks for: something
    --  like Stdout or Exit, or a tuple of them. The other arguments are
    --  strings, which are split into words; lists of strings, which aren't;
    --  CmdOptions; and Maybes of any of those.
    """  #576 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #576 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #576 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #576 (line in Coconut source)
        if not _coconut_match_check_5:  #594 (line in Coconut source)
            if _coconut_match_args_len >= 1 and not _coconut_match_kwargs or ((_coconut_match_args_len > 0) != ("results" in _coconut_match_kwargs)):  #594 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1:]  #594 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("results")  #594 (line in Coconut source)
                _coconut_match_set_name_results = _coconut_match_temp_32  #594 (line in Coconut source)
                if not _coconut_match_kwargs:  #594 (line in Coconut source)
                    _coconut_match_check_5 = True  #594 (line in Coconut source)
            if _coconut_match_check_5:  #594 (line in Coconut source)
                results = _coconut_match_set_name_results  #594 (line in Coconut source)
                args = _coconut_match_set_name_args  #594 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(  #594 (line in Coconut source)
                    _coconut_partial(_results_of, results),  #595 (line in Coconut source)
                    _run_action(_params("cmd", results, args)))  #594 (line in Coconut source)



        if _coconut_match_check_5 is False:  #576 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def cmd[A, B, C, D]', _coconut_match_args, _coconut_match_kwargs)  #576 (line in Coconut source)




@_coconut_tco  #599 (line in Coconut source)
def cmd_(*args: T.Any) -> Action[Unit]:  #599 (line in Coconut source)
    """
    cmd_ :: CmdArguments args => args :-> Action ()
    -- runs a command, whose failure is an error
    """  #603 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda _: (), _run_action(_params("cmd_", (), args)))  #604 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cmd_)  #599 (line in Coconut source)


if TYPE_CHECKING:  #607 (line in Coconut source)
    _coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #607 (line in Coconut source)
    _coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #607 (line in Coconut source)
    _coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #607 (line in Coconut source)
    _coconut_typevar_D_1 = _coconut.typing.TypeVar("_coconut_typevar_D_1", infer_variance=True)  #607 (line in Coconut source)
    @_coconut.typing.overload  #607 (line in Coconut source)
    @_coconut_tco  #607 (line in Coconut source)
    def cmdIO(results: CmdResult[_coconut_typevar_A_2], *args: T.Any) -> IO[_coconut_typevar_A_2]:  #607 (line in Coconut source)
        """
    cmd :: CmdArguments args => args :-> IO r
    -- cmd in IO, for outside of a build
    """  #607 (line in Coconut source)

        return (fmap)(  #622 (line in Coconut source)
            _coconut_partial(_results_of, results),  #623 (line in Coconut source)
            _run_command(_params("cmd", results, args)))  #622 (line in Coconut source)


    @_coconut.typing.overload  #607 (line in Coconut source)
    @_coconut_tco  #607 (line in Coconut source)
    def cmdIO(results: (_coconut.typing.Tuple[CmdResult[_coconut_typevar_A_2], CmdResult[_coconut_typevar_B_1]]), *args: T.Any) -> IO[(_coconut.typing.Tuple[_coconut_typevar_A_2, _coconut_typevar_B_1])]:  #607 (line in Coconut source)
        """
    cmd :: CmdArguments args => args :-> IO r
    -- cmd in IO, for outside of a build
    """  #607 (line in Coconut source)

        return (fmap)(  #622 (line in Coconut source)
            _coconut_partial(_results_of, results),  #623 (line in Coconut source)
            _run_command(_params("cmd", results, args)))  #622 (line in Coconut source)


    @_coconut.typing.overload  #607 (line in Coconut source)
    @_coconut_tco  #607 (line in Coconut source)
    def cmdIO(results: (_coconut.typing.Tuple[CmdResult[_coconut_typevar_A_2], CmdResult[_coconut_typevar_B_1], CmdResult[_coconut_typevar_C_1]]), *args: T.Any) -> IO[(_coconut.typing.Tuple[_coconut_typevar_A_2, _coconut_typevar_B_1, _coconut_typevar_C_1])]:  #607 (line in Coconut source)
        """
    cmd :: CmdArguments args => args :-> IO r
    -- cmd in IO, for outside of a build
    """  #607 (line in Coconut source)

        return (fmap)(  #622 (line in Coconut source)
            _coconut_partial(_results_of, results),  #623 (line in Coconut source)
            _run_command(_params("cmd", results, args)))  #622 (line in Coconut source)


    @_coconut.typing.overload  #607 (line in Coconut source)
    @_coconut_tco  #607 (line in Coconut source)
    def cmdIO(results: (_coconut.typing.Tuple[CmdResult[_coconut_typevar_A_2], CmdResult[_coconut_typevar_B_1], CmdResult[_coconut_typevar_C_1], CmdResult[_coconut_typevar_D_1]]), *args: T.Any) -> IO[(_coconut.typing.Tuple[_coconut_typevar_A_2, _coconut_typevar_B_1, _coconut_typevar_C_1, _coconut_typevar_D_1])]:  #607 (line in Coconut source)
        """
    cmd :: CmdArguments args => args :-> IO r
    -- cmd in IO, for outside of a build
    """  #607 (line in Coconut source)

        return (fmap)(  #622 (line in Coconut source)
            _coconut_partial(_results_of, results),  #623 (line in Coconut source)
            _run_command(_params("cmd", results, args)))  #622 (line in Coconut source)


    @_coconut_tco  #607 (line in Coconut source)
    def cmdIO(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #607 (line in Coconut source)
        """
    cmd :: CmdArguments args => args :-> IO r
    -- cmd in IO, for outside of a build
    """  #607 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #607 (line in Coconut source)
else:  #607 (line in Coconut source)
    @_coconut_tco  #607 (line in Coconut source)
    @_coconut_match_params('0 results, *args')  #607 (line in Coconut source)
    def cmdIO(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #607 (line in Coconut source)
        """
    cmd :: CmdArguments args => args :-> IO r
    -- cmd in IO, for outside of a build
    """  #607 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #607 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #607 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #607 (line in Coconut source)
        if not _coconut_match_check_6:  #622 (line in Coconut source)
            if _coconut_match_args_len >= 1 and not _coconut_match_kwargs or ((_coconut_match_args_len > 0) != ("results" in _coconut_match_kwargs)):  #622 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1:]  #622 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("results")  #622 (line in Coconut source)
                _coconut_match_set_name_results = _coconut_match_temp_33  #622 (line in Coconut source)
                if not _coconut_match_kwargs:  #622 (line in Coconut source)
                    _coconut_match_check_6 = True  #622 (line in Coconut source)
            if _coconut_match_check_6:  #622 (line in Coconut source)
                results = _coconut_match_set_name_results  #622 (line in Coconut source)
                args = _coconut_match_set_name_args  #622 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(  #622 (line in Coconut source)
                    _coconut_partial(_results_of, results),  #623 (line in Coconut source)
                    _run_command(_params("cmd", results, args)))  #622 (line in Coconut source)



        if _coconut_match_check_6 is False:  #607 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def cmdIO[A, B, C, D]', _coconut_match_args, _coconut_match_kwargs)  #607 (line in Coconut source)




@_coconut_tco  #627 (line in Coconut source)
def cmdIO_(*args: T.Any) -> IO[Unit]:  #627 (line in Coconut source)
    """
    cmd_ :: CmdArguments args => args :-> IO ()
    """  #630 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda _: (), _run_command(_params("cmd_", (), args)))  #631 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cmdIO_)  #627 (line in Coconut source)


@_coconut_tco  #634 (line in Coconut source)
def command(  #634 (line in Coconut source)
    results: T.Any,  #635 (line in Coconut source)
    opts: _coconut.typing.Sequence[CmdOption],  #636 (line in Coconut source)
    program: str,  #637 (line in Coconut source)
    args: _coconut.typing.Sequence[str]  #638 (line in Coconut source)
    ) -> Action[T.Any]:  #639 (line in Coconut source)
    """
    command :: CmdResult r => [CmdOption] -> String -> [String] -> Action r
    -- cmd, with a program and its arguments, which aren't split
    """  #643 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(  #644 (line in Coconut source)
        _coconut_partial(_results_of, results),  #645 (line in Coconut source)
        _run_action(_Params("command", _as_results(results), tuple(opts), [program, *args])))  #644 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(command)  #634 (line in Coconut source)


@_coconut_tco  #649 (line in Coconut source)
def command_(opts: _coconut.typing.Sequence[CmdOption], program: str, args: _coconut.typing.Sequence[str]) -> Action[Unit]:  #649 (line in Coconut source)
    """
    command_ :: [CmdOption] -> String -> [String] -> Action ()
    """  #652 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda _: (), _run_action(_Params("command_", (), tuple(opts), [program, *args])))  #653 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(command_)  #649 (line in Coconut source)


@_coconut_tco  #656 (line in Coconut source)
def addPath(before: _coconut.typing.Sequence[str], after: _coconut.typing.Sequence[str]) -> IO[CmdOption]:  #656 (line in Coconut source)
    """
    addPath :: MonadIO m => [String] -> [String] -> m CmdOption
    -- the environment as it is now, with more directories in PATH
    """  #660 (line in Coconut source)
    return _coconut_tail_call_of(IO)(  #661 (line in Coconut source)
        lambda: Env(  #662 (line in Coconut source)
            list(  #663 (line in Coconut source)
                T.cast(T.Dict[str, str], _environment((AddPath(before, after),))).items())))  #664 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addPath)  #656 (line in Coconut source)


@_coconut_tco  #670 (line in Coconut source)
def addEnv(variables: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]) -> IO[CmdOption]:  #670 (line in Coconut source)
    """
    addEnv :: MonadIO m => [(String, String)] -> m CmdOption
    -- the environment as it is now, with more variables
    """  #674 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: Env(list((dict(_os.environ) | dict(variables)).items())))  #675 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addEnv)  #670 (line in Coconut source)


__all__ = [  #678 (line in Coconut source)
    "CmdResult",  #679 (line in Coconut source)
    "Exit",  #680 (line in Coconut source)
    "Stdout",  #681 (line in Coconut source)
    "StdoutTrim",  #682 (line in Coconut source)
    "Stderr",  #683 (line in Coconut source)
    "Stdouterr",  #684 (line in Coconut source)
    "StdoutBS",  #685 (line in Coconut source)
    "StderrBS",  #686 (line in Coconut source)
    "StdouterrBS",  #687 (line in Coconut source)
    "CmdTime",  #688 (line in Coconut source)
    "CmdLine",  #689 (line in Coconut source)
    "Process",  #690 (line in Coconut source)
    "cmd",  #691 (line in Coconut source)
    "cmd_",  #692 (line in Coconut source)
    "cmdIO",  #693 (line in Coconut source)
    "cmdIO_",  #694 (line in Coconut source)
    "command",  #695 (line in Coconut source)
    "command_",  #696 (line in Coconut source)
    "addPath",  #697 (line in Coconut source)
    "addEnv"]  #698 (line in Coconut source)
