#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x73aea2d8

# Compiled with Coconut version 3.4.0-post_dev142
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
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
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
from prelude.base.windows import is_closed  #24 (line in Coconut source)
from prelude.base.types import Unit  #25 (line in Coconut source)
from prelude.base.types import Either  #25 (line in Coconut source)
from prelude.base.types import Left  #25 (line in Coconut source)
from prelude.base.types import Right  #25 (line in Coconut source)
from prelude.base.types import Just  #25 (line in Coconut source)
from prelude.base.types import Nothing  #25 (line in Coconut source)
from prelude.base.types import error  #25 (line in Coconut source)
from prelude.Control.Concurrent.Async import async_  #26 (line in Coconut source)
from prelude.Control.Concurrent.Async import wait  #26 (line in Coconut source)
from prelude.Control.Concurrent.Async import withAsync  #26 (line in Coconut source)
from prelude.Control.Exception import finally_  #27 (line in Coconut source)
from prelude.Control.Exception import mask  #27 (line in Coconut source)
from prelude.Control.Exception import onException  #27 (line in Coconut source)
from prelude.Control.Exception import throwIO  #27 (line in Coconut source)
from prelude.Data.Either import partitionEithers  #28 (line in Coconut source)
from prelude.Data.Traversable import mapM  #29 (line in Coconut source)
from prelude.Development.Shake.FilePath import takeBaseName  #30 (line in Coconut source)
from prelude.Development.Shake.Internal.Action import getShakeOptions  #31 (line in Coconut source)
from prelude.Development.Shake.Internal.Action import getVerbosity  #31 (line in Coconut source)
from prelude.Development.Shake.Internal.Action import putVerbose  #31 (line in Coconut source)
from prelude.Development.Shake.Internal.Action import quietly  #31 (line in Coconut source)
from prelude.Development.Shake.Internal.Action import traced  #31 (line in Coconut source)
from prelude.Development.Shake.Internal.CmdOption import AddEnv  #38 (line in Coconut source)
from prelude.Development.Shake.Internal.CmdOption import AddPath  #38 (line in Coconut source)
from prelude.Development.Shake.Internal.CmdOption import BinaryPipes  #38 (line in Coconut source)
from prelude.Development.Shake.Internal.CmdOption import CloseFileHandles  #38 (line in Coconut source)
from prelude.Development.Shake.Internal.CmdOption import CmdOption  #38 (line in Coconut source)
from prelude.Development.Shake.Internal.CmdOption import Cwd  #38 (line in Coconut source)
from prelude.Development.Shake.Internal.CmdOption import EchoStderr  #38 (line in Coconut source)
from prelude.Development.Shake.Internal.CmdOption import EchoStdout  #38 (line in Coconut source)
from prelude.Development.Shake.Internal.CmdOption import Env  #38 (line in Coconut source)
from prelude.Development.Shake.Internal.CmdOption import FileStderr  #38 (line in Coconut source)
from prelude.Development.Shake.Internal.CmdOption import FileStdin  #38 (line in Coconut source)
from prelude.Development.Shake.Internal.CmdOption import FileStdout  #38 (line in Coconut source)
from prelude.Development.Shake.Internal.CmdOption import InheritStdin  #38 (line in Coconut source)
from prelude.Development.Shake.Internal.CmdOption import NoProcessGroup  #38 (line in Coconut source)
from prelude.Development.Shake.Internal.CmdOption import RemEnv  #38 (line in Coconut source)
from prelude.Development.Shake.Internal.CmdOption import Shell  #38 (line in Coconut source)
from prelude.Development.Shake.Internal.CmdOption import Stdin  #38 (line in Coconut source)
from prelude.Development.Shake.Internal.CmdOption import StdinBS  #38 (line in Coconut source)
from prelude.Development.Shake.Internal.CmdOption import Timeout  #38 (line in Coconut source)
from prelude.Development.Shake.Internal.CmdOption import Traced  #38 (line in Coconut source)
from prelude.Development.Shake.Internal.CmdOption import UserCommand  #38 (line in Coconut source)
from prelude.Development.Shake.Internal.CmdOption import WithStderr  #38 (line in Coconut source)
from prelude.Development.Shake.Internal.CmdOption import WithStdout  #38 (line in Coconut source)
from prelude.Development.Shake.Internal.Monad import Action  #63 (line in Coconut source)
from prelude.Development.Shake.Internal.Monad import liftAction  #63 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import ShakeOptions  #64 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import Verbose  #64 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import Verbosity  #64 (line in Coconut source)
from prelude.System.Exit import ExitCode  #65 (line in Coconut source)
from prelude.System.Exit import ExitFailure  #65 (line in Coconut source)
from prelude.System.Exit import ExitSuccess  #65 (line in Coconut source)
from prelude.System.Process import ProcessHandle  #66 (line in Coconut source)
from prelude.System.Process import _new_group  #66 (line in Coconut source)
from prelude.System.Process import showCommandForUser  #66 (line in Coconut source)
from prelude.System.Time.Extra import sleep  #67 (line in Coconut source)


# What can be found out about a command:


class _Finished(_coconut.NamedTuple("_Finished", [("popen", '_subprocess.Popen[bytes]'), ("code", 'ExitCode'), ("out", 'bytes'), ("err", 'bytes'), ("both", 'bytes'), ("seconds", 'float'), ("line", 'str'), ("binary", 'bool')])):  #73 (line in Coconut source)
    """A command that has run."""  #83 (line in Coconut source)


    __slots__ = ()  #73 (line in Coconut source)
    _coconut_is_data = True  #73 (line in Coconut source)
    __match_args__ = ('popen', 'code', 'out', 'err', 'both', 'seconds', 'line', 'binary')  #73 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #73 (line in Coconut source)
    def __eq__(self, other):  #73 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #73 (line in Coconut source)
    def __hash__(self):  #73 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #73 (line in Coconut source)
    if not TYPE_CHECKING:  #73 (line in Coconut source)
        popen: _subprocess.Popen[bytes]  #73 (line in Coconut source)
        code: ExitCode  #73 (line in Coconut source)
        out: bytes  #73 (line in Coconut source)
        err: bytes  #73 (line in Coconut source)
        both: bytes  #73 (line in Coconut source)
        seconds: float  #73 (line in Coconut source)
        line: str  #73 (line in Coconut source)
        binary: bool  #73 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #73 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #73 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #73 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #73 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #73 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (popen, code, out, err, both, seconds, line, binary,) = _coconut.data_field_getters(8)  #73 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #73 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('popen', 'code', 'out', 'err', 'both', 'seconds', 'line', 'binary'))  #73 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #86 (line in Coconut source)
if TYPE_CHECKING:  #86 (line in Coconut source)
    class _coconut_data_fields_CmdResult(_coconut.typing.Tuple['str', '_coconut.typing.Callable[[_Finished], _coconut_typevar_A_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #86 (line in Coconut source)
        __match_args__ = ('name', 'get')  #86 (line in Coconut source)
        def __new__(cls, name: 'str', get: '_coconut.typing.Callable[[_Finished], _coconut_typevar_A_0]'):  #86 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #86 (line in Coconut source)
        @_coconut.property  #86 (line in Coconut source)
        def name(self) -> 'str':  #86 (line in Coconut source)
            raise _coconut.NotImplementedError()  #86 (line in Coconut source)
        @_coconut.property  #86 (line in Coconut source)
        def get(self) -> '_coconut.typing.Callable[[_Finished], _coconut_typevar_A_0]':  #86 (line in Coconut source)
            raise _coconut.NotImplementedError()  #86 (line in Coconut source)
else:  #86 (line in Coconut source)
    class _coconut_data_fields_CmdResult(_coconut.NamedTuple("CmdResult", [("name", 'str'), ("get", '_coconut.typing.Callable[[_Finished], _coconut_typevar_A_0]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #86 (line in Coconut source)
        __slots__ = ()  #86 (line in Coconut source)
class CmdResult(_coconut_data_fields_CmdResult[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #86 (line in Coconut source)
    """
    class CmdResult a
    -- something to get from a command: Exit, Stdout, StdoutTrim, Stderr,
    --  Stdouterr, CmdTime, CmdLine, or Process, or a tuple of them
    """  #91 (line in Coconut source)
    __slots__ = ()  #86 (line in Coconut source)
    _coconut_is_data = True  #86 (line in Coconut source)
    __match_args__ = ('name', 'get')  #86 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #86 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #86 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #86 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #86 (line in Coconut source)
    def __eq__(self, other):  #86 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #86 (line in Coconut source)
    def __hash__(self):  #86 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #86 (line in Coconut source)
    if not TYPE_CHECKING:  #86 (line in Coconut source)
        name: str  #86 (line in Coconut source)
        get: _coconut.typing.Callable[[_Finished], _coconut_typevar_A_0]  #86 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #86 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #86 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #86 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #86 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #86 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, get,) = _coconut.data_field_getters(2)  #86 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #86 (line in Coconut source)

    def __repr__(self) -> str:  #92 (line in Coconut source)
        return self.name  #92 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'get'))  #92 (line in Coconut source)

@_coconut_tco  #95 (line in Coconut source)
def _as_text(  #95 (line in Coconut source)
    what: bytes,  #96 (line in Coconut source)
    finished: _Finished,  #97 (line in Coconut source)
    errors: str="surrogateescape"  #98 (line in Coconut source)
    ) -> str:  #99 (line in Coconut source)
    _coconut_where_text_0 = what.decode("utf-8", errors)  #101 (line in Coconut source)


    #: the command's exit code, which isn't an error then
    if finished.binary or _os.name != "nt":  #100 (line in Coconut source)
        return _coconut_where_text_0  #100 (line in Coconut source)
    return _coconut_tail_call_of(_coconut_where_text_0.replace)("\r\n", "\n")  #100 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_as_text)  #95 (line in Coconut source)


Exit: CmdResult[ExitCode] = CmdResult("Exit", ((lambda _coconut_obj: _coconut_obj.code) if TYPE_CHECKING else _coconut.operator.attrgetter("code")))  #105 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #105 (line in Coconut source)

#: what it printed
Stdout: CmdResult[str] = CmdResult("Stdout", lambda x: _as_text(x.out, x))  #108 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #108 (line in Coconut source)

#: what it printed, without any whitespace around it
StdoutTrim: CmdResult[str] = CmdResult("StdoutTrim", lambda x: _as_text(x.out, x).strip())  #111 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #111 (line in Coconut source)

#: what it printed to its error output
Stderr: CmdResult[str] = CmdResult("Stderr", lambda x: _as_text(x.err, x))  #114 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #114 (line in Coconut source)

#: what it printed to both
Stdouterr: CmdResult[str] = CmdResult("Stdouterr", lambda x: _as_text(x.both, x))  #117 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #117 (line in Coconut source)

#: Stdout, Stderr, and Stdouterr as bytes
StdoutBS: CmdResult[bytes] = CmdResult("StdoutBS", ((lambda _coconut_obj: _coconut_obj.out) if TYPE_CHECKING else _coconut.operator.attrgetter("out")))  #120 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #120 (line in Coconut source)
StderrBS: CmdResult[bytes] = CmdResult("StderrBS", ((lambda _coconut_obj: _coconut_obj.err) if TYPE_CHECKING else _coconut.operator.attrgetter("err")))  #121 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #121 (line in Coconut source)
StdouterrBS: CmdResult[bytes] = CmdResult("StdouterrBS", ((lambda _coconut_obj: _coconut_obj.both) if TYPE_CHECKING else _coconut.operator.attrgetter("both")))  #122 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #122 (line in Coconut source)

#: how many seconds it took
CmdTime: CmdResult[float] = CmdResult("CmdTime", ((lambda _coconut_obj: _coconut_obj.seconds) if TYPE_CHECKING else _coconut.operator.attrgetter("seconds")))  #125 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #125 (line in Coconut source)

#: the command line
CmdLine: CmdResult[str] = CmdResult("CmdLine", ((lambda _coconut_obj: _coconut_obj.line) if TYPE_CHECKING else _coconut.operator.attrgetter("line")))  #128 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #128 (line in Coconut source)

#: the process itself, without waiting for it to finish
Process: CmdResult[ProcessHandle] = CmdResult("Process", lambda x: ProcessHandle(x.popen))  #131 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #131 (line in Coconut source)


# The arguments:


class _Params(_coconut.NamedTuple("_Params", [("name", 'str'), ("results", 'T.Tuple[CmdResult[T.Any], ...]'), ("opts", 'T.Tuple[CmdOption, ...]'), ("command", 'T.List[str]')])):  #137 (line in Coconut source)
    """What to run, and what for."""  #143 (line in Coconut source)


    __slots__ = ()  #137 (line in Coconut source)
    _coconut_is_data = True  #137 (line in Coconut source)
    __match_args__ = ('name', 'results', 'opts', 'command')  #137 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #137 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #137 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #137 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #137 (line in Coconut source)
    def __eq__(self, other):  #137 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #137 (line in Coconut source)
    def __hash__(self):  #137 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #137 (line in Coconut source)
    if not TYPE_CHECKING:  #137 (line in Coconut source)
        name: str  #137 (line in Coconut source)
        results: T.Tuple[CmdResult[T.Any], ...]  #137 (line in Coconut source)
        opts: T.Tuple[CmdOption, ...]  #137 (line in Coconut source)
        command: T.List[str]  #137 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #137 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #137 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #137 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #137 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #137 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, results, opts, command,) = _coconut.data_field_getters(4)  #137 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #137 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'results', 'opts', 'command'))  #137 (line in Coconut source)

if TYPE_CHECKING:  #146 (line in Coconut source)
    @_coconut_tco  #146 (line in Coconut source)
    def _argument(arg: T.Any) -> T.List[Either[CmdOption, str]]:  #146 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #149 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #150 (line in Coconut source)
        if _coconut.isinstance(arg, str):  #148 (line in Coconut source)
            _coconut_case_arg_0 = arg  #148 (line in Coconut source)
            return list(map(Right, _coconut_case_arg_0.split()))  #148 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #149 (line in Coconut source)
        if _coconut.is_instance(arg, _coconut_case_instance_0):  #149 (line in Coconut source)
            return []  #149 (line in Coconut source)
        if _coconut.isinstance(arg, Just):  #150 (line in Coconut source)
            _coconut_case_arg_1 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(arg))[0]  #150 (line in Coconut source)
            return _argument(_coconut_case_arg_1)  #150 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(CmdOption, _coconut.typing.cast(CmdOption, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #151 (line in Coconut source)
        if _coconut.is_instance(arg, _coconut_case_instance_1):  #151 (line in Coconut source)
            _coconut_case_arg_2 = arg  #151 (line in Coconut source)
            return [Left(_coconut_case_arg_2),]  #151 (line in Coconut source)
        args = arg  #152 (line in Coconut source)
        return [  #152 (line in Coconut source)
            Left(arg) if (isinstance)(arg, CmdOption) else Right(arg) for arg in args]  #153 (line in Coconut source)


else:  #146 (line in Coconut source)
    @_coconut_tco  #146 (line in Coconut source)
    @_coconut_match_params('0 arg', {"arg": 'T.Any', "return": 'T.List[Either[CmdOption, str]]'})  #146 (line in Coconut source)
    def _argument(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #146 (line in Coconut source)

        while True:  #146 (line in Coconut source)
            _coconut_match_check_0 = False  # type: _coconut.bool  #146 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #146 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #146 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #146 (line in Coconut source)
            if not _coconut_match_check_0:  #148 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #148 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("arg" in _coconut_match_kwargs)):  #148 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("arg")  #148 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_0, str):  #148 (line in Coconut source)
                        _coconut_match_set_name_arg = _coconut_match_temp_0  #148 (line in Coconut source)
                        if not _coconut_match_kwargs:  #148 (line in Coconut source)
                            _coconut_match_check_0 = True  #148 (line in Coconut source)
                if _coconut_match_check_0:  #148 (line in Coconut source)
                    arg = _coconut_match_set_name_arg  #148 (line in Coconut source)

                    return list(map(Right, arg.split()))  #148 (line in Coconut source)

            if not _coconut_match_check_0:  #149 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #149 (line in Coconut source)
                if _coconut_match_args_len == 1:  #149 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[0]  #149 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_1, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #149 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_1, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #149 (line in Coconut source)
                        if _coconut_match_temp_2 is not None:  #149 (line in Coconut source)
                            if not _coconut_match_kwargs:  #149 (line in Coconut source)
                                _coconut_match_check_0 = True  #149 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_2 is None:  #149 (line in Coconut source)
                            _coconut_match_check_0 = None  #149 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_1, Nothing, 'Nothing', 0, ())  #149 (line in Coconut source)
                if _coconut_match_check_0:  #149 (line in Coconut source)

                    return []  #149 (line in Coconut source)

            if not _coconut_match_check_0:  #150 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #150 (line in Coconut source)
                if _coconut_match_args_len == 1:  #150 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0]  #150 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_3, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #150 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_3, Just, 'Just', 1)  # type: _coconut_matched_fields  #150 (line in Coconut source)
                        if _coconut_match_temp_4 is not None:  #150 (line in Coconut source)
                            _coconut_match_set_name_arg = _coconut_match_temp_4[0]  #150 (line in Coconut source)
                            if not _coconut_match_kwargs:  #150 (line in Coconut source)
                                _coconut_match_check_0 = True  #150 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_4 is None:  #150 (line in Coconut source)
                            _coconut_match_check_0 = None  #150 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_3, Just, 'Just', 1, ())  #150 (line in Coconut source)
                if _coconut_match_check_0:  #150 (line in Coconut source)
                    arg = _coconut_match_set_name_arg  #150 (line in Coconut source)

                    try:  #150 (line in Coconut source)
                        _coconut_tre_check_0 = _argument is _coconut_recursive_func_0  #150 (line in Coconut source)
                    except _coconut.NameError:  #150 (line in Coconut source)
                        _coconut_tre_check_0 = False  #150 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #150 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (arg,), {}  #150 (line in Coconut source)
                        continue  #150 (line in Coconut source)
                    else:  #150 (line in Coconut source)
                        return _coconut_tail_call_of(_argument)(arg)  #150 (line in Coconut source)


            if not _coconut_match_check_0:  #151 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #151 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("arg" in _coconut_match_kwargs)):  #151 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("arg")  #151 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_5, CmdOption):  #151 (line in Coconut source)
                        _coconut_match_set_name_arg = _coconut_match_temp_5  #151 (line in Coconut source)
                        if not _coconut_match_kwargs:  #151 (line in Coconut source)
                            _coconut_match_check_0 = True  #151 (line in Coconut source)
                if _coconut_match_check_0:  #151 (line in Coconut source)
                    arg = _coconut_match_set_name_arg  #151 (line in Coconut source)

                    return [Left(arg),]  #151 (line in Coconut source)

            if not _coconut_match_check_0:  #152 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #152 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("args" in _coconut_match_kwargs)):  #152 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("args")  #152 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_6  #152 (line in Coconut source)
                    if not _coconut_match_kwargs:  #152 (line in Coconut source)
                        _coconut_match_check_0 = True  #152 (line in Coconut source)
                if _coconut_match_check_0:  #152 (line in Coconut source)
                    args = _coconut_match_set_name_args  #152 (line in Coconut source)

                    return [Left(arg) if (isinstance)(arg, CmdOption) else Right(arg) for arg in args]  #153 (line in Coconut source)



            if not _coconut_match_check_0:  #146 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _argument', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #146 (line in Coconut source)
            return None  #146 (line in Coconut source)

    _coconut_recursive_func_0 = _argument  #146 (line in Coconut source)



def _params(name: str, results: T.Any, args: T.Tuple[T.Any, ...]) -> _Params:  #157 (line in Coconut source)
    opts, command_line = (  #158 (line in Coconut source)
        (partitionEithers)(  #162 (line in Coconut source)
        (flatten)(  #161 (line in Coconut source)
        (map)(_argument, args))))  #160 (line in Coconut source)
    if not command_line:  #164 (line in Coconut source)
        raise error("Error, no executable or arguments given to Development.Shake.cmd")  #165 (line in Coconut source)
    return _Params(name, _as_results(results), tuple(opts), list(command_line))  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_params)  #157 (line in Coconut source)


def _as_results(results: T.Any) -> T.Tuple[CmdResult[T.Any], ...]:  #169 (line in Coconut source)
    return (results,) if (_coconut.isinstance)(results, CmdResult) else tuple(results)  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_as_results)  #169 (line in Coconut source)


@_coconut_tco  #173 (line in Coconut source)
def _results_of(results: T.Any, finished: _Finished) -> T.Any:  #173 (line in Coconut source)
    if (_coconut.isinstance)(results, CmdResult):  #175 (line in Coconut source)
        return _coconut_tail_call_of(results.get)(finished)  #174 (line in Coconut source)
    return tuple((result.get(finished) for result in results))  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_results_of)  #173 (line in Coconut source)


def _shown_command(args: T.List[str]) -> str:  #180 (line in Coconut source)
    return " ".join(  #181 (line in Coconut source)
        [arg  #182 (line in Coconut source)
        if arg and not _re.search(r"[\s\"']" if _os.name == "nt" else r"[\s\"'\\]", arg)  #183 (line in Coconut source)
        else showCommandForUser(arg, [])  #184 (line in Coconut source)
        for arg in args])  #185 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shown_command)  #180 (line in Coconut source)


def _last(tp: type, opts: _coconut.typing.Iterable[CmdOption], default: T.Any) -> T.Any:  #189 (line in Coconut source)
    """What's in the last option of a type."""  #190 (line in Coconut source)
    return (  #191 (line in Coconut source)
        (lambda found: found[-1] if found else default)(  #193 (line in Coconut source)
        [T.cast(T.Any, opt)[0] for opt in opts if (isinstance)(opt, tp)]))  #192 (line in Coconut source)


# In an action:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_last)  #189 (line in Coconut source)


@_coconut_tco  #200 (line in Coconut source)
def _run_action(params: _Params) -> Action[_coconut.typing.Optional[_Finished]]:  #200 (line in Coconut source)
    return _coconut_tail_call_of((bind))(getShakeOptions, (lambda opts: (bind)(getVerbosity, _coconut_partial(_run_with,  #201 (line in Coconut source)
        opts, params._replace(opts=(*opts.shakeCommandOptions, *params.opts))))))  #202 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_action)  #200 (line in Coconut source)


if TYPE_CHECKING:  #206 (line in Coconut source)
    @_coconut_tco  #206 (line in Coconut source)
    def _run_with(opts: ShakeOptions, params: _Params, verbosity: Verbosity) -> Action[_coconut.typing.Optional[_Finished]]:  #206 (line in Coconut source)

        if not params.results and not opts.shakeRunCommands:  #212 (line in Coconut source)
            return pure(None)  #213 (line in Coconut source)
        _coconut_where_cwd_0 = _last(Cwd, params.opts, None)  #223 (line in Coconut source)
        _coconut_where_directory_0 = "" if _coconut_where_cwd_0 is None else f"cd {_coconut_where_cwd_0}; "  #224 (line in Coconut source)
        _coconut_where_name_0 = _last(Traced, params.opts, takeBaseName(  #225 (line in Coconut source)
            params.command[0].split()[0] if Shell() in params.opts else params.command[0]))  #226 (line in Coconut source)
        _coconut_where_act_0 = (  #228 (line in Coconut source)
            traced(_coconut_where_name_0, _run_command(params))  #229 (line in Coconut source)
            if  #230 (line in Coconut source)
            _coconut_where_name_0 else liftAction(_run_command(params)))  #231 (line in Coconut source)


        # Running a command:


        return (seqM)(  #214 (line in Coconut source)
            putVerbose(  #218 (line in Coconut source)
            _coconut_where_directory_0 + _last(UserCommand, params.opts, _shown_command(params.command))), (  #219 (line in Coconut source)
            quietly(_coconut_where_act_0) if verbosity >= Verbose() else _coconut_where_act_0))  #221 (line in Coconut source)

else:  #206 (line in Coconut source)
    @_coconut_tco  #206 (line in Coconut source)
    @_coconut_match_params('0 opts, params, verbosity', {"opts": 'ShakeOptions', "params": '_Params', "verbosity": 'Verbosity', "return": 'Action[_coconut.typing.Optional[_Finished]]'})  #206 (line in Coconut source)
    def _run_with(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #206 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #206 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #206 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #206 (line in Coconut source)
        if not _coconut_match_check_1:  #208 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("opts" not in _coconut_match_kwargs) and ("params" not in _coconut_match_kwargs):  #208 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_args[0]  #208 (line in Coconut source)
                _coconut_match_set_name_params = _coconut_match_args[1]  #208 (line in Coconut source)
                if not _coconut_match_kwargs:  #208 (line in Coconut source)
                    _coconut_match_check_1 = True  #208 (line in Coconut source)
            if _coconut_match_check_1:  #208 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #208 (line in Coconut source)
                params = _coconut_match_set_name_params  #208 (line in Coconut source)
                if not params.results and not opts.shakeRunCommands:  #212 (line in Coconut source)

                    return _coconut_tail_call_of(pure)(None)  #213 (line in Coconut source)
                else:  #212 (line in Coconut source)
                    _coconut_match_check_1 = False  #208 (line in Coconut source)

        if not _coconut_match_check_1:  #214 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("params" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("verbosity" in _coconut_match_kwargs)):  #214 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("params")  #214 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("verbosity")  #214 (line in Coconut source)
                _coconut_match_set_name_params = _coconut_match_temp_7  #214 (line in Coconut source)
                _coconut_match_set_name_verbosity = _coconut_match_temp_8  #214 (line in Coconut source)
                if not _coconut_match_kwargs:  #214 (line in Coconut source)
                    _coconut_match_check_1 = True  #214 (line in Coconut source)
            if _coconut_match_check_1:  #214 (line in Coconut source)
                params = _coconut_match_set_name_params  #214 (line in Coconut source)
                verbosity = _coconut_match_set_name_verbosity  #214 (line in Coconut source)

                _coconut_where_cwd_0 = _last(Cwd, params.opts, None)  #223 (line in Coconut source)
                _coconut_where_directory_0 = "" if _coconut_where_cwd_0 is None else f"cd {_coconut_where_cwd_0}; "  #224 (line in Coconut source)
                _coconut_where_name_0 = _last(Traced, params.opts, takeBaseName(  #225 (line in Coconut source)
                    params.command[0].split()[0] if Shell() in params.opts else params.command[0]))  #226 (line in Coconut source)
                _coconut_where_act_0 = (traced(_coconut_where_name_0, _run_command(params))  #229 (line in Coconut source)
                    if  #230 (line in Coconut source)
                    _coconut_where_name_0 else liftAction(_run_command(params)))  #231 (line in Coconut source)





                return _coconut_tail_call_of((seqM))(  #220 (line in Coconut source)
                    putVerbose(  #218 (line in Coconut source)
                    _coconut_where_directory_0 + _last(UserCommand, params.opts, _shown_command(params.command))), (  #219 (line in Coconut source)
                    quietly(_coconut_where_act_0) if verbosity >= Verbose() else _coconut_where_act_0))  #221 (line in Coconut source)


        if _coconut_match_check_1 is False:  #206 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _run_with', _coconut_match_args, _coconut_match_kwargs)  #206 (line in Coconut source)




def _environment(opts: T.Tuple[CmdOption, ...]) -> _coconut.typing.Optional[T.Dict[str, str]]:  #238 (line in Coconut source)
    if not any(((isinstance)(opt, (Env, AddEnv, RemEnv, AddPath)) for opt in opts)):  #239 (line in Coconut source)
        return None  #240 (line in Coconut source)
    given = [  #241 (line in Coconut source)
        variable for opt in opts if (isinstance)(opt, Env) for variable in opt.variables]  #242 (line in Coconut source)
    removed = {opt.name for opt in opts if (isinstance)(opt, RemEnv)}  #244 (line in Coconut source)
    added = {opt.name: opt.value for opt in opts if (isinstance)(opt, AddEnv)}  #245 (line in Coconut source)
    kept = ({  #246 (line in Coconut source)
            name: value  #248 (line in Coconut source)
            for name, value in (given or _os.environ.items())  #249 (line in Coconut source)
            if name not in removed}  #250 (line in Coconut source)
        | added)  #252 (line in Coconut source)
    paths = [opt for opt in opts if (isinstance)(opt, AddPath)]  #254 (line in Coconut source)
    name = next((  #255 (line in Coconut source)
            name  #257 (line in Coconut source)
            for name in kept  #258 (line in Coconut source)
            if (name.upper() if _os.name == "nt" else name) == "PATH"),  #259 (line in Coconut source)
        "PATH")  #261 (line in Coconut source)
    return kept if not paths else kept | {name: _os.pathsep.join([  #263 (line in Coconut source)
        *(directory for path in reversed(paths) for directory in path.before),  #264 (line in Coconut source)
        *filter(None, [kept.get(name),]),  #265 (line in Coconut source)
        *(directory for path in paths for directory in path.after)])}  #266 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_environment)  #238 (line in Coconut source)


if TYPE_CHECKING:  #270 (line in Coconut source)
    _Sink = _coconut.TypeAliasType("_Sink", '_coconut.typing.Callable[[bytes], T.Any]')  # type: _coconut.typing.TypeAlias  #270 (line in Coconut source)
else:  #270 (line in Coconut source)
    _Sink = _coconut_type_alias('_Sink', '_coconut.typing.Callable[[bytes], T.Any]', _coconut.globals())  #270 (line in Coconut source)



def _echo(stream: T.TextIO, what: bytes) -> None:  #273 (line in Coconut source)
    if hasattr(stream, "buffer"):  #274 (line in Coconut source)
        stream.flush()  #275 (line in Coconut source)
        stream.buffer.write(what)  #276 (line in Coconut source)
    else:  #277 (line in Coconut source)
        stream.write(what.decode("utf-8", "replace"))  #278 (line in Coconut source)
    stream.flush()  #279 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_echo)  #273 (line in Coconut source)


class _Output(_coconut.NamedTuple("_Output", [("echo", '_coconut.typing.Optional[T.TextIO]'), ("files", 'T.Tuple[T.BinaryIO, ...]'), ("buffers", 'T.Tuple[T.List[bytes], ...]')])):  #282 (line in Coconut source)
    """Where something that a command prints goes."""  #287 (line in Coconut source)

    __slots__ = ()  #282 (line in Coconut source)
    _coconut_is_data = True  #282 (line in Coconut source)
    __match_args__ = ('echo', 'files', 'buffers')  #282 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #282 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #282 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #282 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #282 (line in Coconut source)
    def __eq__(self, other):  #282 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #282 (line in Coconut source)
    def __hash__(self):  #282 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #282 (line in Coconut source)
    if not TYPE_CHECKING:  #282 (line in Coconut source)
        echo: _coconut.typing.Optional[T.TextIO]  #282 (line in Coconut source)
        files: T.Tuple[T.BinaryIO, ...]  #282 (line in Coconut source)
        buffers: T.Tuple[T.List[bytes], ...]  #282 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #282 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #282 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #282 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #282 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #282 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (echo, files, buffers,) = _coconut.data_field_getters(3)  #282 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #282 (line in Coconut source)

    def sinks(self) -> T.List[_Sink]:  #289 (line in Coconut source)
        return [*([_coconut_partial(_echo, self.echo),] if self.echo is not None else []),  #290 (line in Coconut source)
            *map(((lambda _coconut_obj: _coconut_obj.write) if TYPE_CHECKING else _coconut.operator.attrgetter("write")), self.files),  #291 (line in Coconut source)
            *map(((lambda _coconut_obj: _coconut_obj.append) if TYPE_CHECKING else _coconut.operator.attrgetter("append")), self.buffers)]  #292 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('echo', 'files', 'buffers'))  #289 (line in Coconut source)

if TYPE_CHECKING:  #296 (line in Coconut source)
    def _output_handle(output: _Output) -> T.Any:  #296 (line in Coconut source)
        # (without copying anything, if possible)
        if _coconut.isinstance(output, _Output) and output.echo is None and _coconut.isinstance(output.files, _coconut.abc.Sequence) and not _coconut.isinstance(output.files, (_coconut.str, _coconut.bytes)) and _coconut.len(output.files) == 0 and _coconut.isinstance(output.buffers, _coconut.abc.Sequence) and not _coconut.isinstance(output.buffers, (_coconut.str, _coconut.bytes)) and _coconut.len(output.buffers) == 0 and _coconut.bool():  #299 (line in Coconut source)
            return _subprocess.DEVNULL  #299 (line in Coconut source)
        if _coconut.isinstance(output, _Output) and output.echo is None and _coconut.isinstance(output.files, _coconut.abc.Sequence) and not _coconut.isinstance(output.files, (_coconut.str, _coconut.bytes)) and _coconut.len(output.files) == 1 and _coconut.isinstance(output.buffers, _coconut.abc.Sequence) and not _coconut.isinstance(output.buffers, (_coconut.str, _coconut.bytes)) and _coconut.len(output.buffers) == 0 and _coconut.bool():  #300 (line in Coconut source)
            file = output.files[0]  # pyright: ignore[reportGeneralTypeIssues]  #300 (line in Coconut source)
            return file  #300 (line in Coconut source)
        if _coconut.isinstance(output, _Output) and _coconut.isinstance(output.files, _coconut.abc.Sequence) and not _coconut.isinstance(output.files, (_coconut.str, _coconut.bytes)) and _coconut.len(output.files) == 0 and _coconut.isinstance(output.buffers, _coconut.abc.Sequence) and not _coconut.isinstance(output.buffers, (_coconut.str, _coconut.bytes)) and _coconut.len(output.buffers) == 0 and _coconut.bool():  #301 (line in Coconut source)
            echo = output.echo  #301 (line in Coconut source)
            if echo is not None:  #301 (line in Coconut source)
                return None  #301 (line in Coconut source)
        return _subprocess.PIPE  #302 (line in Coconut source)


else:  #296 (line in Coconut source)
    @_coconut_match_params('1 output', {"output": '_Output', "return": 'T.Any'})  #296 (line in Coconut source)
    def _output_handle(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #296 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #296 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #296 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #296 (line in Coconut source)
        if not _coconut_match_check_2:  #299 (line in Coconut source)
            if not TYPE_CHECKING:  #299 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], _Output)) if _coconut_match_args_len == 1 else False  #299 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #299 (line in Coconut source)
                if _coconut_match_args_len == 1:  #299 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[0]  #299 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_9, _Output)):  #299 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_match_temp_9 if _coconut_type(_coconut_match_temp_9) is _Output and _coconut.len(_coconut_match_temp_9) == 3 else _coconut_match_data_fields(_coconut_match_temp_9, _Output, '_Output', 3)  #299 (line in Coconut source)
                        if (_coconut_match_temp_10 is not None) and (_coconut_match_temp_10[0] is None):  #299 (line in Coconut source)
                            _coconut_match_temp_11 = _coconut_match_temp_10[1]  #299 (line in Coconut source)
                            _coconut_match_temp_12 = _coconut_match_temp_10[2]  #299 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list) or _coconut.isinstance(_coconut_match_temp_11, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_11, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_11) == 0) and ((_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list) or _coconut.isinstance(_coconut_match_temp_12, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_12, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_12) == 0):  #299 (line in Coconut source)
                                if not _coconut_match_kwargs:  #299 (line in Coconut source)
                                    _coconut_match_check_2 = True  #299 (line in Coconut source)
                if _coconut_match_check_2:  #299 (line in Coconut source)
                    if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_11, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_12, _coconut.str_like_types)):  #299 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_Output(None, (), ()))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #299 (line in Coconut source)

                    return _subprocess.DEVNULL  #299 (line in Coconut source)

        if not _coconut_match_check_2:  #300 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #300 (line in Coconut source)
                if _coconut_match_args_len == 1:  #300 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[0]  #300 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_13, _Output)):  #300 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_temp_13 if _coconut_type(_coconut_match_temp_13) is _Output and _coconut.len(_coconut_match_temp_13) == 3 else _coconut_match_data_fields(_coconut_match_temp_13, _Output, '_Output', 3)  #300 (line in Coconut source)
                        if (_coconut_match_temp_14 is not None) and (_coconut_match_temp_14[0] is None):  #300 (line in Coconut source)
                            _coconut_match_temp_15 = _coconut_match_temp_14[1]  #300 (line in Coconut source)
                            _coconut_match_temp_16 = _coconut_match_temp_14[2]  #300 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list) or _coconut.isinstance(_coconut_match_temp_15, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_15, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_15) == 1) and ((_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list) or _coconut.isinstance(_coconut_match_temp_16, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_16, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_16) == 0):  #300 (line in Coconut source)
                                _coconut_match_set_name_file = _coconut_match_temp_15[0]  #300 (line in Coconut source)
                                if not _coconut_match_kwargs:  #300 (line in Coconut source)
                                    _coconut_match_check_2 = True  #300 (line in Coconut source)
                if _coconut_match_check_2:  #300 (line in Coconut source)
                    file = _coconut_match_set_name_file  #300 (line in Coconut source)
                    if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_15, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_16, _coconut.str_like_types)):  #300 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_Output(None, (file,), ()))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #300 (line in Coconut source)

                    return file  #300 (line in Coconut source)

        if not _coconut_match_check_2:  #301 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #301 (line in Coconut source)
                if _coconut_match_args_len == 1:  #301 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[0]  #301 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_17, _Output)):  #301 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_temp_17 if _coconut_type(_coconut_match_temp_17) is _Output and _coconut.len(_coconut_match_temp_17) == 3 else _coconut_match_data_fields(_coconut_match_temp_17, _Output, '_Output', 3)  #301 (line in Coconut source)
                        if _coconut_match_temp_18 is not None:  #301 (line in Coconut source)
                            _coconut_match_set_name_echo = _coconut_match_temp_18[0]  #301 (line in Coconut source)
                            _coconut_match_temp_19 = _coconut_match_temp_18[1]  #301 (line in Coconut source)
                            _coconut_match_temp_20 = _coconut_match_temp_18[2]  #301 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_19, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_19, _coconut.list) or _coconut.isinstance(_coconut_match_temp_19, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_19, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_19) == 0) and ((_coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_20, _coconut.list) or _coconut.isinstance(_coconut_match_temp_20, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_20, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_20) == 0):  #301 (line in Coconut source)
                                if not _coconut_match_kwargs:  #301 (line in Coconut source)
                                    _coconut_match_check_2 = True  #301 (line in Coconut source)
                if _coconut_match_check_2:  #301 (line in Coconut source)
                    echo = _coconut_match_set_name_echo  #301 (line in Coconut source)
                    if echo is not None:  #301 (line in Coconut source)
                        if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_19, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_19, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_19, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_20, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_20, _coconut.str_like_types)):  #301 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_Output(echo, (), ()) if echo is not None)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #301 (line in Coconut source)

                        return None  #301 (line in Coconut source)
                    else:  #301 (line in Coconut source)
                        _coconut_match_check_2 = False  #301 (line in Coconut source)

        if not _coconut_match_check_2:  #302 (line in Coconut source)
            if _coconut_match_args_len == 1:  #302 (line in Coconut source)
                if not _coconut_match_kwargs:  #302 (line in Coconut source)
                    _coconut_match_check_2 = True  #302 (line in Coconut source)
            if _coconut_match_check_2:  #302 (line in Coconut source)

                return _subprocess.PIPE  #302 (line in Coconut source)



        if _coconut_match_check_2 is False:  #296 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _output_handle', _coconut_match_args, _coconut_match_kwargs)  #296 (line in Coconut source)




if TYPE_CHECKING:  #305 (line in Coconut source)
    @_coconut_tco  #305 (line in Coconut source)
    def _input_handle(opts: _coconut.typing.Sequence[CmdOption]) -> T.Any:  #305 (line in Coconut source)

        _coconut_case_fields_2 = _coconut_match_fields(None, FileStdin, 'FileStdin', 1)  # type: _coconut_matched_fields  #308 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((opts,)))  #307 (line in Coconut source)
        if _coconut.isinstance(opts, _coconut.abc.Sequence) and not _coconut.isinstance(opts, (_coconut.str, _coconut.bytes)) and _coconut.len(opts) == 0:  #307 (line in Coconut source)
            return _subprocess.DEVNULL  #307 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((opts,)))  #308 (line in Coconut source)
        if _coconut.isinstance(opts, _coconut.abc.Sequence) and not _coconut.isinstance(opts, (_coconut.str, _coconut.bytes)) and _coconut.len(opts) == 1 and _coconut.bool():  #308 (line in Coconut source)
            _coconut_case_item_0 = opts[0]  # pyright: ignore[reportGeneralTypeIssues]  #308 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, FileStdin)  #308 (line in Coconut source)
            path = _coconut.data_fields_tuple(_coconut.fields_of(FileStdin)(_coconut_case_item_0))[0]  #308 (line in Coconut source)
            return open(path, "rb")  #308 (line in Coconut source)
        if all((opt == InheritStdin() for opt in opts)):  #309 (line in Coconut source)
            return None  #309 (line in Coconut source)
        return _subprocess.PIPE  #310 (line in Coconut source)


else:  #305 (line in Coconut source)
    @_coconut_tco  #305 (line in Coconut source)
    @_coconut_match_params('0 opts', {"opts": '_coconut.typing.Sequence[CmdOption]', "return": 'T.Any'})  #305 (line in Coconut source)
    def _input_handle(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #305 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #305 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #305 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #305 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #305 (line in Coconut source)
        if not _coconut_match_check_3:  #307 (line in Coconut source)
            if not TYPE_CHECKING:  #307 (line in Coconut source)
                _coconut_case_fact_1 = (_coconut.len(_coconut_match_args[0]) if (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[0], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 1 else -1  #307 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 == 0:  #307 (line in Coconut source)
                if _coconut_match_args_len == 1:  #307 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[0]  #307 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list) or _coconut.isinstance(_coconut_match_temp_21, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_21, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_21) == 0):  #307 (line in Coconut source)
                        if not _coconut_match_kwargs:  #307 (line in Coconut source)
                            _coconut_match_check_3 = True  #307 (line in Coconut source)
                if _coconut_match_check_3:  #307 (line in Coconut source)
                    if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_21, _coconut.str_like_types)):  #307 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #307 (line in Coconut source)

                    return _subprocess.DEVNULL  #307 (line in Coconut source)

        if not _coconut_match_check_3:  #308 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 == 1:  #308 (line in Coconut source)
                if _coconut_match_args_len == 1:  #308 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[0]  #308 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_22, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_22, _coconut.list) or _coconut.isinstance(_coconut_match_temp_22, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_22, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_22) == 1):  #308 (line in Coconut source)
                        _coconut_match_temp_23 = _coconut_match_temp_22[0]  #308 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_23, FileStdin if TYPE_CHECKING or _coconut_type(FileStdin) is _coconut_type else _coconut_checkable(FileStdin)):  #308 (line in Coconut source)
                            _coconut_match_temp_24 = _coconut_match_fields(_coconut_match_temp_23, FileStdin, 'FileStdin', 1)  # type: _coconut_matched_fields  #308 (line in Coconut source)
                            if _coconut_match_temp_24 is not None:  #308 (line in Coconut source)
                                _coconut_match_set_name_path = _coconut_match_temp_24[0]  #308 (line in Coconut source)
                                if not _coconut_match_kwargs:  #308 (line in Coconut source)
                                    _coconut_match_check_3 = True  #308 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_24 is None:  #308 (line in Coconut source)
                                _coconut_match_check_3 = None  #308 (line in Coconut source)
                                _coconut_match_left_out_1 = (_coconut_match_temp_23, FileStdin, 'FileStdin', 1, ())  #308 (line in Coconut source)
                if _coconut_match_check_3:  #308 (line in Coconut source)
                    path = _coconut_match_set_name_path  #308 (line in Coconut source)
                    if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_22, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_22, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_22, _coconut.str_like_types)):  #308 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([FileStdin(path)])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #308 (line in Coconut source)

                    return _coconut_tail_call_of(open)(path, "rb")  #308 (line in Coconut source)

        if not _coconut_match_check_3:  #309 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #309 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("opts" in _coconut_match_kwargs)):  #309 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("opts")  #309 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_temp_25  #309 (line in Coconut source)
                if not _coconut_match_kwargs:  #309 (line in Coconut source)
                    _coconut_match_check_3 = True  #309 (line in Coconut source)
            if _coconut_match_check_3:  #309 (line in Coconut source)
                opts = _coconut_match_set_name_opts  #309 (line in Coconut source)
                if all((opt == InheritStdin() for opt in opts)):  #309 (line in Coconut source)

                    return None  #309 (line in Coconut source)
                else:  #309 (line in Coconut source)
                    _coconut_match_check_3 = False  #309 (line in Coconut source)

        if not _coconut_match_check_3:  #310 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #310 (line in Coconut source)
            if _coconut_match_args_len == 1:  #310 (line in Coconut source)
                if not _coconut_match_kwargs:  #310 (line in Coconut source)
                    _coconut_match_check_3 = True  #310 (line in Coconut source)
            if _coconut_match_check_3:  #310 (line in Coconut source)

                return _subprocess.PIPE  #310 (line in Coconut source)



        if not _coconut_match_check_3:  #305 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _input_handle', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_1)  #305 (line in Coconut source)




if TYPE_CHECKING:  #313 (line in Coconut source)
    @_coconut_tco  #313 (line in Coconut source)
    def _input_bytes(opt: CmdOption) -> bytes:  #313 (line in Coconut source)

        _coconut_case_fields_3 = _coconut_match_fields(None, Stdin, 'Stdin', 1)  # type: _coconut_matched_fields  #315 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, StdinBS, 'StdinBS', 1)  # type: _coconut_matched_fields  #316 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, FileStdin, 'FileStdin', 1)  # type: _coconut_matched_fields  #317 (line in Coconut source)
        if _coconut.isinstance(opt, Stdin):  #315 (line in Coconut source)
            text = _coconut.data_fields_tuple(_coconut.fields_of(Stdin)(opt))[0]  #315 (line in Coconut source)
            return text.encode("utf-8", "surrogateescape")  #315 (line in Coconut source)
        if _coconut.isinstance(opt, StdinBS):  #316 (line in Coconut source)
            data_ = _coconut.data_fields_tuple(_coconut.fields_of(StdinBS)(opt))[0]  #316 (line in Coconut source)
            return data_  #316 (line in Coconut source)
        if _coconut.isinstance(opt, FileStdin):  #317 (line in Coconut source)
            path = _coconut.data_fields_tuple(_coconut.fields_of(FileStdin)(opt))[0]  #317 (line in Coconut source)
            with open(path, "rb") as file:  #318 (line in Coconut source)
                return file.read()  #319 (line in Coconut source)

            return None  #317 (line in Coconut source)
        return b""  #320 (line in Coconut source)


else:  #313 (line in Coconut source)
    @_coconut_tco  #313 (line in Coconut source)
    @_coconut_match_params('1 opt', {"opt": 'CmdOption', "return": 'bytes'})  #313 (line in Coconut source)
    def _input_bytes(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #313 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #313 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #313 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #313 (line in Coconut source)
        if not _coconut_match_check_4:  #315 (line in Coconut source)
            if _coconut_match_args_len == 1:  #315 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0]  #315 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_26, Stdin if TYPE_CHECKING or _coconut_type(Stdin) is _coconut_type else _coconut_checkable(Stdin)):  #315 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_fields(_coconut_match_temp_26, Stdin, 'Stdin', 1)  # type: _coconut_matched_fields  #315 (line in Coconut source)
                    if _coconut_match_temp_27 is not None:  #315 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_27[0]  #315 (line in Coconut source)
                        if not _coconut_match_kwargs:  #315 (line in Coconut source)
                            _coconut_match_check_4 = True  #315 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_27 is None:  #315 (line in Coconut source)
                        _coconut_match_check_4 = None  #315 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_26, Stdin, 'Stdin', 1, ())  #315 (line in Coconut source)
            if _coconut_match_check_4:  #315 (line in Coconut source)
                text = _coconut_match_set_name_text  #315 (line in Coconut source)

                return _coconut_tail_call_of(text.encode)("utf-8", "surrogateescape")  #315 (line in Coconut source)

        if not _coconut_match_check_4:  #316 (line in Coconut source)
            if _coconut_match_args_len == 1:  #316 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0]  #316 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_28, StdinBS if TYPE_CHECKING or _coconut_type(StdinBS) is _coconut_type else _coconut_checkable(StdinBS)):  #316 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_fields(_coconut_match_temp_28, StdinBS, 'StdinBS', 1)  # type: _coconut_matched_fields  #316 (line in Coconut source)
                    if _coconut_match_temp_29 is not None:  #316 (line in Coconut source)
                        _coconut_match_set_name_data_ = _coconut_match_temp_29[0]  #316 (line in Coconut source)
                        if not _coconut_match_kwargs:  #316 (line in Coconut source)
                            _coconut_match_check_4 = True  #316 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_29 is None:  #316 (line in Coconut source)
                        _coconut_match_check_4 = None  #316 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_28, StdinBS, 'StdinBS', 1, ())  #316 (line in Coconut source)
            if _coconut_match_check_4:  #316 (line in Coconut source)
                data_ = _coconut_match_set_name_data_  #316 (line in Coconut source)

                return data_  #316 (line in Coconut source)

        if not _coconut_match_check_4:  #317 (line in Coconut source)
            if _coconut_match_args_len == 1:  #317 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0]  #317 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_30, FileStdin if TYPE_CHECKING or _coconut_type(FileStdin) is _coconut_type else _coconut_checkable(FileStdin)):  #317 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_fields(_coconut_match_temp_30, FileStdin, 'FileStdin', 1)  # type: _coconut_matched_fields  #317 (line in Coconut source)
                    if _coconut_match_temp_31 is not None:  #317 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_31[0]  #317 (line in Coconut source)
                        if not _coconut_match_kwargs:  #317 (line in Coconut source)
                            _coconut_match_check_4 = True  #317 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_31 is None:  #317 (line in Coconut source)
                        _coconut_match_check_4 = None  #317 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_30, FileStdin, 'FileStdin', 1, ())  #317 (line in Coconut source)
            if _coconut_match_check_4:  #317 (line in Coconut source)
                path = _coconut_match_set_name_path  #317 (line in Coconut source)

                with open(path, "rb") as file:  #318 (line in Coconut source)
                    return file.read()  #319 (line in Coconut source)

        if not _coconut_match_check_4:  #320 (line in Coconut source)
            if _coconut_match_args_len == 1:  #320 (line in Coconut source)
                if not _coconut_match_kwargs:  #320 (line in Coconut source)
                    _coconut_match_check_4 = True  #320 (line in Coconut source)
            if _coconut_match_check_4:  #320 (line in Coconut source)

                return b""  #320 (line in Coconut source)



        if not _coconut_match_check_4:  #313 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _input_bytes', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_4 is None and _coconut_match_left_out_2)  #313 (line in Coconut source)




# what to do in other threads
# what it has printed: to its output, to its error output, to either, and
#  what to say if it fails
class _Running(_coconut.NamedTuple("_Running", [("popen", '_subprocess.Popen[bytes]'), ("pumps", 'T.List[_coconut.typing.Callable[[], None]]'), ("files", 'T.List[T.BinaryIO]'), ("start", 'float'), ("out", 'T.List[bytes]'), ("err", 'T.List[bytes]'), ("both", 'T.List[bytes]'), ("kept", 'T.List[bytes]')])):  #323 (line in Coconut source)
    """A command that's running."""  #336 (line in Coconut source)


    __slots__ = ()  #323 (line in Coconut source)
    _coconut_is_data = True  #323 (line in Coconut source)
    __match_args__ = ('popen', 'pumps', 'files', 'start', 'out', 'err', 'both', 'kept')  #323 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #323 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #323 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #323 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #323 (line in Coconut source)
    def __eq__(self, other):  #323 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #323 (line in Coconut source)
    def __hash__(self):  #323 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #323 (line in Coconut source)
    if not TYPE_CHECKING:  #323 (line in Coconut source)
        popen: _subprocess.Popen[bytes]  #323 (line in Coconut source)
        pumps: T.List[_coconut.typing.Callable[[], None]]  #323 (line in Coconut source)
        files: T.List[T.BinaryIO]  #323 (line in Coconut source)
        start: float  #323 (line in Coconut source)
        out: T.List[bytes]  #323 (line in Coconut source)
        err: T.List[bytes]  #323 (line in Coconut source)
        both: T.List[bytes]  #323 (line in Coconut source)
        kept: T.List[bytes]  #323 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #323 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #323 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #323 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #323 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #323 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (popen, pumps, files, start, out, err, both, kept,) = _coconut.data_field_getters(8)  #323 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #323 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('popen', 'pumps', 'files', 'start', 'out', 'err', 'both', 'kept'))  #323 (line in Coconut source)

def _pump(pipe: T.IO[bytes], sinks: T.List[_Sink]) -> None:  #339 (line in Coconut source)
    with pipe:  #340 (line in Coconut source)
        consume(  #341 (line in Coconut source)
            (sink(chunk)  #342 (line in Coconut source)
            for chunk in iter((lambda: pipe.read(1 << 16)), b"")  #343 (line in Coconut source)
            for sink in sinks))  #344 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pump)  #339 (line in Coconut source)


def _feed(pipe: T.IO[bytes], opts: _coconut.typing.Sequence[CmdOption]) -> None:  #348 (line in Coconut source)
    try:  #349 (line in Coconut source)
        with pipe:  #350 (line in Coconut source)
            consume(map(_coconut_base_compose(_input_bytes, (pipe.write, 0, False)), opts))  #351 (line in Coconut source)
    except OSError as err:  #352 (line in Coconut source)
        # (it doesn't have to want all of its input)
        if not is_closed(err):  #354 (line in Coconut source)
            raise  #355 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_feed)  #348 (line in Coconut source)


def _command_line(params: _Params) -> T.List[str]:  #358 (line in Coconut source)
    return ([_os.environ.get("COMSPEC", "cmd.exe"), "/d/q/c"] if _os.name == "nt" else ["/bin/sh", "-c"]) + [  #359 (line in Coconut source)
        " ".join(params.command),  #360 (line in Coconut source)
        ] if Shell() in params.opts else params.command  #361 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_command_line)  #358 (line in Coconut source)


_output_results = {"Stdout", "StdoutTrim", "StdoutBS"}  #364 (line in Coconut source)
_error_results = {"Stderr", "StderrBS"}  #365 (line in Coconut source)
_both_results = {"Stdouterr", "StdouterrBS"}  #366 (line in Coconut source)


def _start(params: _Params) -> _Running:  #369 (line in Coconut source)
    opts = params.opts  #370 (line in Coconut source)
    wanted = {result.name for result in params.results}  #371 (line in Coconut source)
    in_background = "Process" in wanted  #372 (line in Coconut source)
    inputs = [  #373 (line in Coconut source)
        opt for opt in opts if (isinstance)(opt, (Stdin, StdinBS, FileStdin, InheritStdin))]  #374 (line in Coconut source)
    out_paths = [opt.path for opt in opts if (isinstance)(opt, FileStdout)]  #376 (line in Coconut source)
    err_paths = [opt.path for opt in opts if (isinstance)(opt, FileStderr)]  #377 (line in Coconut source)
    files = {  #378 (line in Coconut source)
        path: open(path, "wb", buffering=0)  #379 (line in Coconut source)
        for path in dict.fromkeys(out_paths + err_paths)}  #380 (line in Coconut source)
    out: T.List[bytes] = []  #382 (line in Coconut source)
    err: T.List[bytes] = []  #383 (line in Coconut source)
    both: T.List[bytes] = []  #384 (line in Coconut source)
    kept: T.List[bytes] = []  #385 (line in Coconut source)

    def output(  #387 (line in Coconut source)
        own: T.Set[str],  #388 (line in Coconut source)
        stream: T.TextIO,  #389 (line in Coconut source)
        paths: T.List[str],  #390 (line in Coconut source)
        echo: type,  #391 (line in Coconut source)
        keep: bool,  #392 (line in Coconut source)
        buffer: T.List[bytes]):  #393 (line in Coconut source)
        return _Output(  #394 (line in Coconut source)
            stream if _last(  #395 (line in Coconut source)
                echo, opts, not (own | _both_results) & wanted and not paths  #396 (line in Coconut source)
            ) else None,  #397 (line in Coconut source)
            tuple((files[path] for path in dict.fromkeys(paths))), (  #398 (line in Coconut source)
                *([buffer,] if own & wanted else []),  #400 (line in Coconut source)
                *([both,] if _both_results & wanted else []),  #401 (line in Coconut source)
                *([kept,] if keep else [])))  #402 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(output, None, lambda: {"T": lambda: T, "str": lambda: str,  #387 (line in Coconut source)
        "type": lambda: type,  #391 (line in Coconut source)
        "bool": lambda: bool,  #392 (line in Coconut source)
        "bytes": lambda: bytes})  #393 (line in Coconut source)


    out_to = output(  #406 (line in Coconut source)
        _output_results,  #407 (line in Coconut source)
        _sys.stdout,  #408 (line in Coconut source)
        out_paths,  #409 (line in Coconut source)
        EchoStdout,  #410 (line in Coconut source)
        _last(WithStdout, opts, False) and not in_background,  #411 (line in Coconut source)
        out)  #412 (line in Coconut source)
    err_to = output(  #414 (line in Coconut source)
        _error_results,  #415 (line in Coconut source)
        _sys.stderr,  #416 (line in Coconut source)
        err_paths,  #417 (line in Coconut source)
        EchoStderr,  #418 (line in Coconut source)
        _last(WithStderr, opts, True) and not in_background,  #419 (line in Coconut source)
        err)  #420 (line in Coconut source)
    directories = [opt.directory for opt in opts if (isinstance)(opt, Cwd)]  #422 (line in Coconut source)
    popen: _subprocess.Popen[bytes] = T.cast(T.Any, _subprocess.Popen)(  #423 (line in Coconut source)
        _command_line(params),  #424 (line in Coconut source)
        cwd=_os.path.join(*directories) if directories else None,  #425 (line in Coconut source)
        env=_environment(opts),  #426 (line in Coconut source)
        stdin=_input_handle(inputs),  #427 (line in Coconut source)
        stdout=_output_handle(out_to),  #428 (line in Coconut source)
        stderr=_output_handle(err_to),  #429 (line in Coconut source)
        bufsize=0,  #430 (line in Coconut source)
        close_fds=CloseFileHandles() in opts,  #431 (line in Coconut source)
        **(_new_group() if NoProcessGroup() not in opts else {}))  #432 (line in Coconut source)
    return _Running(  #434 (line in Coconut source)
        popen, [*(  #435 (line in Coconut source)
                [lambda: _feed(T.cast(T.Any, popen.stdin), inputs),]  #438 (line in Coconut source)
                if popen.stdin is not None  #439 (line in Coconut source)
                else []), *(  #440 (line in Coconut source)
                [lambda: _pump(T.cast(T.Any, popen.stdout), out_to.sinks()),]  #443 (line in Coconut source)
                if popen.stdout is not None  #444 (line in Coconut source)
                else []), *(  #445 (line in Coconut source)
                [lambda: _pump(T.cast(T.Any, popen.stderr), err_to.sinks()),]  #448 (line in Coconut source)
                if popen.stderr is not None  #449 (line in Coconut source)
                else [])],  #450 (line in Coconut source)
        list(files.values()),  #453 (line in Coconut source)
        _time.monotonic(),  #454 (line in Coconut source)
        out,  #455 (line in Coconut source)
        err,  #456 (line in Coconut source)
        both,  #457 (line in Coconut source)
        kept)  #458 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_start)  #369 (line in Coconut source)


def _signal_group(popen: _subprocess.Popen[bytes], sig: int) -> None:  #462 (line in Coconut source)
    try:  #463 (line in Coconut source)
        _os.killpg(popen.pid, sig)  #464 (line in Coconut source)
    except (ProcessLookupError, PermissionError):  #465 (line in Coconut source)
        # (they have all ended)
        return  #467 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_signal_group)  #462 (line in Coconut source)


def _ends_within(popen: _subprocess.Popen[bytes], seconds: float) -> bool:  #470 (line in Coconut source)
    try:  #471 (line in Coconut source)
        popen.wait(seconds)  #472 (line in Coconut source)
        return True  #473 (line in Coconut source)
    except _subprocess.TimeoutExpired:  #474 (line in Coconut source)
        return False  #475 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ends_within)  #470 (line in Coconut source)


def _abort(params: _Params, popen: _subprocess.Popen[bytes]) -> (_coconut.typing.Tuple[()]):  #478 (line in Coconut source)
    """Stops a command, and what it started, which get some time to end by themselves."""  #479 (line in Coconut source)
    in_group = _os.name != "nt" and NoProcessGroup() not in params.opts  #480 (line in Coconut source)
    if in_group:  #481 (line in Coconut source)
        _signal_group(popen, _signal.SIGINT)  #482 (line in Coconut source)
    if not (in_group and _ends_within(popen, 3)):  #483 (line in Coconut source)
        popen.terminate()  #484 (line in Coconut source)
    if not _ends_within(popen, 3):  #485 (line in Coconut source)
        popen.kill()  #486 (line in Coconut source)
    if in_group:  #487 (line in Coconut source)
        _signal_group(popen, _signal.SIGKILL)  #488 (line in Coconut source)
    return ()  #489 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_abort)  #478 (line in Coconut source)


def _close_all(files: T.List[T.BinaryIO]) -> (_coconut.typing.Tuple[()]):  #492 (line in Coconut source)
    return ((lambda _: ())(consume(map(((lambda _coconut_obj: _coconut_obj.close()) if TYPE_CHECKING else _coconut.operator.methodcaller("close")), files))))  #493 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_close_all)  #492 (line in Coconut source)


@_coconut_tco  #497 (line in Coconut source)
def _run_command(params: _Params) -> IO[_Finished]:  #497 (line in Coconut source)
    return _coconut_tail_call_of(mask(lambda restore: IO(lambda: _start(params)).__bind__(  #498 (line in Coconut source)
        lambda running: (onException)(restore(_go_on(params, running)), IO(  #499 (line in Coconut source)
            lambda: _abort(params, running.popen)))  #500 (line in Coconut source)
        )).__bind__)(lambda finished: _check(params, finished[0], finished[1]))  #502 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_command)  #497 (line in Coconut source)


@do  #505 (line in Coconut source)
@_coconut_lazy_annotated  #506 (line in Coconut source)
async def _go_on(params: _Params, running: _Running) -> IO[(_coconut.typing.Tuple[_Finished, T.List[bytes]])]:  #506 (line in Coconut source)
    pumps = await mapM((lambda pump: async_(IO(pump))), running.pumps)  #507 (line in Coconut source)
    done = (finally_)(mapM_(wait, pumps), IO(lambda: _close_all(running.files)))  #508 (line in Coconut source)
    if Process in params.results:  #509 (line in Coconut source)
        await async_(done)  #510 (line in Coconut source)
        return pure((_finished(params, running, ExitSuccess()), []))  #511 (line in Coconut source)
    # (a thread that waits for a process can't be interrupted, but this one can)
    process = await async_(IO(running.popen.wait))  #513 (line in Coconut source)
    seconds = _last(Timeout, params.opts, None)  #514 (line in Coconut source)
    stop = (  #515 (line in Coconut source)
        pure(())  #516 (line in Coconut source)
        if seconds is None  #517 (line in Coconut source)
        else (seqM)(sleep(seconds), IO(lambda: _abort(params, running.popen))))  #518 (line in Coconut source)
    code = await withAsync(stop, lambda _: (seqM)(done, wait(process)))  #520 (line in Coconut source)
    return pure((  #521 (line in Coconut source)
            _finished(params, running, ExitFailure(code) if code else ExitSuccess()),  #523 (line in Coconut source)
            running.kept))  #524 (line in Coconut source)



def _finished(  #529 (line in Coconut source)
    params: _Params,  #530 (line in Coconut source)
    running: _Running,  #531 (line in Coconut source)
    code: ExitCode) -> _Finished:  #532 (line in Coconut source)
    return _Finished(  #533 (line in Coconut source)
        running.popen,  #534 (line in Coconut source)
        code,  #535 (line in Coconut source)
        b"".join(running.out),  #536 (line in Coconut source)
        b"".join(running.err),  #537 (line in Coconut source)
        b"".join(running.both),  #538 (line in Coconut source)
        _time.monotonic() - running.start,  #539 (line in Coconut source)
        _last(UserCommand, params.opts, _shown_command(params.command)),  #540 (line in Coconut source)
        BinaryPipes() in params.opts)  #541 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_finished)  #529 (line in Coconut source)


@_coconut_tco  #545 (line in Coconut source)
def _check(params: _Params, finished: _Finished, kept: T.List[bytes]) -> IO[_Finished]:  #545 (line in Coconut source)
    if finished.code == ExitSuccess() or Exit in params.results:  #547 (line in Coconut source)
        return _coconut_tail_call_of(pure)(finished)  #547 (line in Coconut source)
    return _coconut_tail_call_of(throwIO)(OSError(_failure(params, finished, kept)))  #548 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check)  #545 (line in Coconut source)


def _failure(params: _Params, finished: _Finished, kept: T.List[bytes]) -> str:  #552 (line in Coconut source)
    actual = _shown_command(_command_line(params))  #553 (line in Coconut source)
    directories = [opt.directory for opt in params.opts if (isinstance)(opt, Cwd)]  #554 (line in Coconut source)
    captured = (  #555 (line in Coconut source)
        (["Stderr",] if _last(WithStderr, params.opts, True) else [])  #556 (line in Coconut source)
        + (["Stdout",] if _last(WithStdout, params.opts, False) else []))  #557 (line in Coconut source)
    text = _as_text(b"".join(kept), finished, "replace").lstrip("\n")  #559 (line in Coconut source)
    return "\n".join([  #560 (line in Coconut source)
        f"Development.Shake.{params.name}, system command failed",  #561 (line in Coconut source)
        f"Command line: {actual}", *(  #562 (line in Coconut source)
            [f"Original command line: {finished.line}",]  #564 (line in Coconut source)
            if finished.line != actual  #565 (line in Coconut source)
            else []), *(  #566 (line in Coconut source)
            [f"Current directory: {_os.path.realpath(_os.path.join(*directories))}",]  #569 (line in Coconut source)
            if directories  #570 (line in Coconut source)
            else []),  #571 (line in Coconut source)
        f"Exit code: {T.cast(T.Any, finished.code).code}",  #573 (line in Coconut source)
        "Stderr not captured because WithStderr False was used" if not captured  #574 (line in Coconut source)
        else f"{' and '.join(captured)} {('was' if len(captured) == 1 else 'were')} empty" if not text  #575 (line in Coconut source)
        else f"{' and '.join(captured)}:\n{text}"])  #576 (line in Coconut source)


# What's exported:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_failure)  #552 (line in Coconut source)


if TYPE_CHECKING:  #583 (line in Coconut source)
    _coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #583 (line in Coconut source)
    _coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #583 (line in Coconut source)
    _coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #583 (line in Coconut source)
    _coconut_typevar_D_0 = _coconut.typing.TypeVar("_coconut_typevar_D_0", infer_variance=True)  #583 (line in Coconut source)
    @_coconut.typing.overload  #583 (line in Coconut source)
    @_coconut_tco  #583 (line in Coconut source)
    def cmd(results: CmdResult[_coconut_typevar_A_1], *args: T.Any) -> Action[_coconut_typevar_A_1]:  #583 (line in Coconut source)
        """
    cmd :: CmdArguments args => args :-> Action r
    -- runs a command, and gives what its first argument asks for: something
    --  like Stdout or Exit, or a tuple of them. The other arguments are
    --  strings, which are split into words; lists of strings, which aren't;
    --  CmdOptions; and Maybes of any of those.
    """  #583 (line in Coconut source)

        return (fmap)(  #601 (line in Coconut source)
            _coconut_partial(_results_of, results),  #602 (line in Coconut source)
            _run_action(_params("cmd", results, args)))  #601 (line in Coconut source)


    @_coconut.typing.overload  #583 (line in Coconut source)
    @_coconut_tco  #583 (line in Coconut source)
    def cmd(results: (_coconut.typing.Tuple[CmdResult[_coconut_typevar_A_1], CmdResult[_coconut_typevar_B_0]]), *args: T.Any) -> Action[(_coconut.typing.Tuple[_coconut_typevar_A_1, _coconut_typevar_B_0])]:  #583 (line in Coconut source)
        """
    cmd :: CmdArguments args => args :-> Action r
    -- runs a command, and gives what its first argument asks for: something
    --  like Stdout or Exit, or a tuple of them. The other arguments are
    --  strings, which are split into words; lists of strings, which aren't;
    --  CmdOptions; and Maybes of any of those.
    """  #583 (line in Coconut source)

        return (fmap)(  #601 (line in Coconut source)
            _coconut_partial(_results_of, results),  #602 (line in Coconut source)
            _run_action(_params("cmd", results, args)))  #601 (line in Coconut source)


    @_coconut.typing.overload  #583 (line in Coconut source)
    @_coconut_tco  #583 (line in Coconut source)
    def cmd(results: (_coconut.typing.Tuple[CmdResult[_coconut_typevar_A_1], CmdResult[_coconut_typevar_B_0], CmdResult[_coconut_typevar_C_0]]), *args: T.Any) -> Action[(_coconut.typing.Tuple[_coconut_typevar_A_1, _coconut_typevar_B_0, _coconut_typevar_C_0])]:  #583 (line in Coconut source)
        """
    cmd :: CmdArguments args => args :-> Action r
    -- runs a command, and gives what its first argument asks for: something
    --  like Stdout or Exit, or a tuple of them. The other arguments are
    --  strings, which are split into words; lists of strings, which aren't;
    --  CmdOptions; and Maybes of any of those.
    """  #583 (line in Coconut source)

        return (fmap)(  #601 (line in Coconut source)
            _coconut_partial(_results_of, results),  #602 (line in Coconut source)
            _run_action(_params("cmd", results, args)))  #601 (line in Coconut source)


    @_coconut.typing.overload  #583 (line in Coconut source)
    @_coconut_tco  #583 (line in Coconut source)
    def cmd(results: (_coconut.typing.Tuple[CmdResult[_coconut_typevar_A_1], CmdResult[_coconut_typevar_B_0], CmdResult[_coconut_typevar_C_0], CmdResult[_coconut_typevar_D_0]]), *args: T.Any) -> Action[(_coconut.typing.Tuple[_coconut_typevar_A_1, _coconut_typevar_B_0, _coconut_typevar_C_0, _coconut_typevar_D_0])]:  #583 (line in Coconut source)
        """
    cmd :: CmdArguments args => args :-> Action r
    -- runs a command, and gives what its first argument asks for: something
    --  like Stdout or Exit, or a tuple of them. The other arguments are
    --  strings, which are split into words; lists of strings, which aren't;
    --  CmdOptions; and Maybes of any of those.
    """  #583 (line in Coconut source)

        return (fmap)(  #601 (line in Coconut source)
            _coconut_partial(_results_of, results),  #602 (line in Coconut source)
            _run_action(_params("cmd", results, args)))  #601 (line in Coconut source)


    @_coconut_tco  #583 (line in Coconut source)
    def cmd(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #583 (line in Coconut source)
        """
    cmd :: CmdArguments args => args :-> Action r
    -- runs a command, and gives what its first argument asks for: something
    --  like Stdout or Exit, or a tuple of them. The other arguments are
    --  strings, which are split into words; lists of strings, which aren't;
    --  CmdOptions; and Maybes of any of those.
    """  #583 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #583 (line in Coconut source)
else:  #583 (line in Coconut source)
    @_coconut_tco  #583 (line in Coconut source)
    @_coconut_match_params('0 results, *args')  #583 (line in Coconut source)
    def cmd(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #583 (line in Coconut source)
        """
    cmd :: CmdArguments args => args :-> Action r
    -- runs a command, and gives what its first argument asks for: something
    --  like Stdout or Exit, or a tuple of them. The other arguments are
    --  strings, which are split into words; lists of strings, which aren't;
    --  CmdOptions; and Maybes of any of those.
    """  #583 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #583 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #583 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #583 (line in Coconut source)
        if not _coconut_match_check_5:  #601 (line in Coconut source)
            if _coconut_match_args_len >= 1 and not _coconut_match_kwargs or ((_coconut_match_args_len > 0) != ("results" in _coconut_match_kwargs)):  #601 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1:]  #601 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("results")  #601 (line in Coconut source)
                _coconut_match_set_name_results = _coconut_match_temp_32  #601 (line in Coconut source)
                if not _coconut_match_kwargs:  #601 (line in Coconut source)
                    _coconut_match_check_5 = True  #601 (line in Coconut source)
            if _coconut_match_check_5:  #601 (line in Coconut source)
                results = _coconut_match_set_name_results  #601 (line in Coconut source)
                args = _coconut_match_set_name_args  #601 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(  #601 (line in Coconut source)
                    _coconut_partial(_results_of, results),  #602 (line in Coconut source)
                    _run_action(_params("cmd", results, args)))  #601 (line in Coconut source)



        if _coconut_match_check_5 is False:  #583 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def cmd[A, B, C, D]', _coconut_match_args, _coconut_match_kwargs)  #583 (line in Coconut source)




@_coconut_tco  #606 (line in Coconut source)
def cmd_(*args: T.Any) -> Action[Unit]:  #606 (line in Coconut source)
    """
    cmd_ :: CmdArguments args => args :-> Action ()
    -- runs a command, whose failure is an error
    """  #610 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda _: (), _run_action(_params("cmd_", (), args)))  #611 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cmd_)  #606 (line in Coconut source)


if TYPE_CHECKING:  #614 (line in Coconut source)
    _coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #614 (line in Coconut source)
    _coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #614 (line in Coconut source)
    _coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #614 (line in Coconut source)
    _coconut_typevar_D_1 = _coconut.typing.TypeVar("_coconut_typevar_D_1", infer_variance=True)  #614 (line in Coconut source)
    @_coconut.typing.overload  #614 (line in Coconut source)
    @_coconut_tco  #614 (line in Coconut source)
    def cmdIO(results: CmdResult[_coconut_typevar_A_2], *args: T.Any) -> IO[_coconut_typevar_A_2]:  #614 (line in Coconut source)
        """
    cmd :: CmdArguments args => args :-> IO r
    -- cmd in IO, for outside of a build
    """  #614 (line in Coconut source)

        return (fmap)(  #629 (line in Coconut source)
            _coconut_partial(_results_of, results),  #630 (line in Coconut source)
            _run_command(_params("cmd", results, args)))  #629 (line in Coconut source)


    @_coconut.typing.overload  #614 (line in Coconut source)
    @_coconut_tco  #614 (line in Coconut source)
    def cmdIO(results: (_coconut.typing.Tuple[CmdResult[_coconut_typevar_A_2], CmdResult[_coconut_typevar_B_1]]), *args: T.Any) -> IO[(_coconut.typing.Tuple[_coconut_typevar_A_2, _coconut_typevar_B_1])]:  #614 (line in Coconut source)
        """
    cmd :: CmdArguments args => args :-> IO r
    -- cmd in IO, for outside of a build
    """  #614 (line in Coconut source)

        return (fmap)(  #629 (line in Coconut source)
            _coconut_partial(_results_of, results),  #630 (line in Coconut source)
            _run_command(_params("cmd", results, args)))  #629 (line in Coconut source)


    @_coconut.typing.overload  #614 (line in Coconut source)
    @_coconut_tco  #614 (line in Coconut source)
    def cmdIO(results: (_coconut.typing.Tuple[CmdResult[_coconut_typevar_A_2], CmdResult[_coconut_typevar_B_1], CmdResult[_coconut_typevar_C_1]]), *args: T.Any) -> IO[(_coconut.typing.Tuple[_coconut_typevar_A_2, _coconut_typevar_B_1, _coconut_typevar_C_1])]:  #614 (line in Coconut source)
        """
    cmd :: CmdArguments args => args :-> IO r
    -- cmd in IO, for outside of a build
    """  #614 (line in Coconut source)

        return (fmap)(  #629 (line in Coconut source)
            _coconut_partial(_results_of, results),  #630 (line in Coconut source)
            _run_command(_params("cmd", results, args)))  #629 (line in Coconut source)


    @_coconut.typing.overload  #614 (line in Coconut source)
    @_coconut_tco  #614 (line in Coconut source)
    def cmdIO(results: (_coconut.typing.Tuple[CmdResult[_coconut_typevar_A_2], CmdResult[_coconut_typevar_B_1], CmdResult[_coconut_typevar_C_1], CmdResult[_coconut_typevar_D_1]]), *args: T.Any) -> IO[(_coconut.typing.Tuple[_coconut_typevar_A_2, _coconut_typevar_B_1, _coconut_typevar_C_1, _coconut_typevar_D_1])]:  #614 (line in Coconut source)
        """
    cmd :: CmdArguments args => args :-> IO r
    -- cmd in IO, for outside of a build
    """  #614 (line in Coconut source)

        return (fmap)(  #629 (line in Coconut source)
            _coconut_partial(_results_of, results),  #630 (line in Coconut source)
            _run_command(_params("cmd", results, args)))  #629 (line in Coconut source)


    @_coconut_tco  #614 (line in Coconut source)
    def cmdIO(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #614 (line in Coconut source)
        """
    cmd :: CmdArguments args => args :-> IO r
    -- cmd in IO, for outside of a build
    """  #614 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #614 (line in Coconut source)
else:  #614 (line in Coconut source)
    @_coconut_tco  #614 (line in Coconut source)
    @_coconut_match_params('0 results, *args')  #614 (line in Coconut source)
    def cmdIO(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #614 (line in Coconut source)
        """
    cmd :: CmdArguments args => args :-> IO r
    -- cmd in IO, for outside of a build
    """  #614 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #614 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #614 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #614 (line in Coconut source)
        if not _coconut_match_check_6:  #629 (line in Coconut source)
            if _coconut_match_args_len >= 1 and not _coconut_match_kwargs or ((_coconut_match_args_len > 0) != ("results" in _coconut_match_kwargs)):  #629 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1:]  #629 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("results")  #629 (line in Coconut source)
                _coconut_match_set_name_results = _coconut_match_temp_33  #629 (line in Coconut source)
                if not _coconut_match_kwargs:  #629 (line in Coconut source)
                    _coconut_match_check_6 = True  #629 (line in Coconut source)
            if _coconut_match_check_6:  #629 (line in Coconut source)
                results = _coconut_match_set_name_results  #629 (line in Coconut source)
                args = _coconut_match_set_name_args  #629 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(  #629 (line in Coconut source)
                    _coconut_partial(_results_of, results),  #630 (line in Coconut source)
                    _run_command(_params("cmd", results, args)))  #629 (line in Coconut source)



        if _coconut_match_check_6 is False:  #614 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def cmdIO[A, B, C, D]', _coconut_match_args, _coconut_match_kwargs)  #614 (line in Coconut source)




@_coconut_tco  #634 (line in Coconut source)
def cmdIO_(*args: T.Any) -> IO[Unit]:  #634 (line in Coconut source)
    """
    cmd_ :: CmdArguments args => args :-> IO ()
    """  #637 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda _: (), _run_command(_params("cmd_", (), args)))  #638 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cmdIO_)  #634 (line in Coconut source)


@_coconut_tco  #641 (line in Coconut source)
def command(  #641 (line in Coconut source)
    results: T.Any,  #642 (line in Coconut source)
    opts: _coconut.typing.Sequence[CmdOption],  #643 (line in Coconut source)
    program: str,  #644 (line in Coconut source)
    args: _coconut.typing.Sequence[str]  #645 (line in Coconut source)
    ) -> Action[T.Any]:  #646 (line in Coconut source)
    """
    command :: CmdResult r => [CmdOption] -> String -> [String] -> Action r
    -- cmd, with a program and its arguments, which aren't split
    """  #650 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(  #651 (line in Coconut source)
        _coconut_partial(_results_of, results),  #652 (line in Coconut source)
        _run_action(_Params("command", _as_results(results), tuple(opts), [program, *args])))  #651 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(command)  #641 (line in Coconut source)


@_coconut_tco  #656 (line in Coconut source)
def command_(opts: _coconut.typing.Sequence[CmdOption], program: str, args: _coconut.typing.Sequence[str]) -> Action[Unit]:  #656 (line in Coconut source)
    """
    command_ :: [CmdOption] -> String -> [String] -> Action ()
    """  #659 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda _: (), _run_action(_Params("command_", (), tuple(opts), [program, *args])))  #660 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(command_)  #656 (line in Coconut source)


@_coconut_tco  #663 (line in Coconut source)
def addPath(before: _coconut.typing.Sequence[str], after: _coconut.typing.Sequence[str]) -> IO[CmdOption]:  #663 (line in Coconut source)
    """
    addPath :: MonadIO m => [String] -> [String] -> m CmdOption
    -- the environment as it is now, with more directories in PATH
    """  #667 (line in Coconut source)
    return _coconut_tail_call_of(IO)(  #668 (line in Coconut source)
        lambda: Env(  #669 (line in Coconut source)
            list(  #670 (line in Coconut source)
                T.cast(T.Dict[str, str], _environment((AddPath(before, after),))).items())))  #671 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addPath)  #663 (line in Coconut source)


@_coconut_tco  #677 (line in Coconut source)
def addEnv(variables: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]) -> IO[CmdOption]:  #677 (line in Coconut source)
    """
    addEnv :: MonadIO m => [(String, String)] -> m CmdOption
    -- the environment as it is now, with more variables
    """  #681 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: Env(list((dict(_os.environ) | dict(variables)).items())))  #682 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addEnv)  #677 (line in Coconut source)


__all__ = [  #685 (line in Coconut source)
    "CmdResult",  #686 (line in Coconut source)
    "Exit",  #687 (line in Coconut source)
    "Stdout",  #688 (line in Coconut source)
    "StdoutTrim",  #689 (line in Coconut source)
    "Stderr",  #690 (line in Coconut source)
    "Stdouterr",  #691 (line in Coconut source)
    "StdoutBS",  #692 (line in Coconut source)
    "StderrBS",  #693 (line in Coconut source)
    "StdouterrBS",  #694 (line in Coconut source)
    "CmdTime",  #695 (line in Coconut source)
    "CmdLine",  #696 (line in Coconut source)
    "Process",  #697 (line in Coconut source)
    "cmd",  #698 (line in Coconut source)
    "cmd_",  #699 (line in Coconut source)
    "cmdIO",  #700 (line in Coconut source)
    "cmdIO_",  #701 (line in Coconut source)
    "command",  #702 (line in Coconut source)
    "command_",  #703 (line in Coconut source)
    "addPath",  #704 (line in Coconut source)
    "addEnv"]  #705 (line in Coconut source)
