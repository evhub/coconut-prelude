#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x65dbb1c7

# Compiled with Coconut version 3.4.0-post_dev34
# This file was compiled from ../../../prelude-source/System/Process/Typed.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
System.Process.Typed (the typed-process package): running other programs,
with what's connected to their input and output in their configuration's type:

    # a config is made by setting things one after another
    out, err = unIO(proc("sort", ["-r"]) |> setStdin$(byteStringInput(b"a\nb\n")) |> readProcess_)

    # interacting with a process while it runs
    config = proc("cat", []) |> setStdin$(createPipe) |> setStdout$(byteStringOutput)
    withProcessWait_(config, p => (
        hPutStr(getStdin(p), "hello") `seqM` hClose(getStdin(p)) `seqM` atomically(getStdout(p))
    ))

A str is a config too, as it is in Haskell with OverloadedStrings: a command
for the shell if it has any spaces, and otherwise a program's name. So
readProcess_("ls -l") works.

Functions whose names end in an underscore throw an ExitCodeException if the
process fails, with what it wrote if that was being read. Handles are text
Handles, as in System.Process, and byteStringOutput's results are bytes.

A process that's still running when withProcessTerm and the like are done
with it is terminated, and so is one whose thread gets an exception.

Haskell's setDelegateCtlc isn't here, as Python has no way to hand over
Ctrl-C from any thread but the main one.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev34', '39', True)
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
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
    _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
    if _coconut_loaded_header is not None:
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
        _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
if _coconut_other_header is not None:
    _coconut_sys.modules['__coconut__'] = _coconut_other_header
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



if TYPE_CHECKING:  #29 (line in Coconut source)
    import typing as T  #29 (line in Coconut source)
else:  #29 (line in Coconut source)
    try:  #29 (line in Coconut source)
        T = _coconut.typing  #29 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #29 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #29 (line in Coconut source)
import subprocess as _subprocess  #30 (line in Coconut source)

from prelude.base.classes import bind  #32 (line in Coconut source)
from prelude.base.classes import fmap  #32 (line in Coconut source)
from prelude.base.classes import pure  #32 (line in Coconut source)
from prelude.base.classes import seqM  #32 (line in Coconut source)
from prelude.base.io import IO  #33 (line in Coconut source)
from prelude.base.show import show  #34 (line in Coconut source)
from prelude.base.types import Either  #35 (line in Coconut source)
from prelude.base.types import Just  #35 (line in Coconut source)
from prelude.base.types import Left  #35 (line in Coconut source)
from prelude.base.types import Maybe  #35 (line in Coconut source)
from prelude.base.types import Right  #35 (line in Coconut source)
from prelude.base.types import Unit  #35 (line in Coconut source)
from prelude.base.types import either  #35 (line in Coconut source)
from prelude.base.types import nothing  #35 (line in Coconut source)
from prelude.Control.Concurrent import forkIO  #36 (line in Coconut source)
from prelude.Control.Concurrent.STM.TMVar import TMVar  #37 (line in Coconut source)
from prelude.Control.Concurrent.STM.TMVar import newEmptyTMVarIO  #37 (line in Coconut source)
from prelude.Control.Concurrent.STM.TMVar import putTMVar  #37 (line in Coconut source)
from prelude.Control.Concurrent.STM.TMVar import readTMVar  #37 (line in Coconut source)
from prelude.Control.Concurrent.STM.TMVar import tryReadTMVar  #37 (line in Coconut source)
from prelude.Control.Exception import bracket  #38 (line in Coconut source)
from prelude.Control.Exception import finally_  #38 (line in Coconut source)
from prelude.Control.Exception import mask_  #38 (line in Coconut source)
from prelude.Control.Exception import onException  #38 (line in Coconut source)
from prelude.Control.Monad import foldM  #39 (line in Coconut source)
from prelude.Control.Monad.STM import STM  #40 (line in Coconut source)
from prelude.Control.Monad.STM import atomically  #40 (line in Coconut source)
from prelude.Control.Monad.STM import throwSTM  #40 (line in Coconut source)
from prelude.System.Exit import ExitCode  #41 (line in Coconut source)
from prelude.System.Exit import ExitFailure  #41 (line in Coconut source)
from prelude.System.Exit import ExitSuccess  #41 (line in Coconut source)
from prelude.System.Process import CreatePipe  #42 (line in Coconut source)
from prelude.System.Process import CreateProcess  #42 (line in Coconut source)
from prelude.System.Process import Inherit  #42 (line in Coconut source)
from prelude.System.Process import NoStream  #42 (line in Coconut source)
from prelude.System.Process import ProcessHandle  #42 (line in Coconut source)
from prelude.System.Process import ShellCommand  #42 (line in Coconut source)
from prelude.System.Process import StdStream  #42 (line in Coconut source)
from prelude.System.Process import UseHandle  #42 (line in Coconut source)
from prelude.System.Process import createProcess  #42 (line in Coconut source)
from prelude.System.Process import terminateProcess  #42 (line in Coconut source)
from prelude.System.Process import waitForProcess  #42 (line in Coconut source)
import prelude.System.Process as _P  #55 (line in Coconut source)


if TYPE_CHECKING:  #58 (line in Coconut source)
    Handle = _coconut.TypeAliasType("Handle", 'T.Any')  # type: _coconut.typing.TypeAlias  #58 (line in Coconut source)
else:  #58 (line in Coconut source)
    Handle = _coconut_type_alias('Handle', 'T.Any', _coconut.globals())  #58 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #60 (line in Coconut source)
if TYPE_CHECKING:  #60 (line in Coconut source)
    _Created = _coconut.TypeAliasType("_Created", 'IO[(_coconut.typing.Tuple[_coconut_typevar_A_0, IO[T.Any]])]', type_params=(_coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  #60 (line in Coconut source)
else:  #60 (line in Coconut source)
    _Created = _coconut_type_alias('_Created', 'IO[(_coconut.typing.Tuple[_coconut_typevar_A_0, IO[T.Any]])]', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #60 (line in Coconut source)



_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #63 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #73 (line in Coconut source)
if TYPE_CHECKING:  #63 (line in Coconut source)
    class _coconut_data_fields_StreamSpec(_coconut.typing.Tuple['StdStream', '_coconut.typing.Callable[[T.Any, Maybe[Handle]], _Created[_coconut_typevar_A_1]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #63 (line in Coconut source)
        __match_args__ = ('ssStream', 'ssCreate')  #63 (line in Coconut source)
        def __new__(cls,  #63 (line in Coconut source)
            ssStream: 'StdStream',  #64 (line in Coconut source)
            ssCreate: '_coconut.typing.Callable[[T.Any, Maybe[Handle]], _Created[_coconut_typevar_A_1]]'):  #65 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #63 (line in Coconut source)
        @_coconut.property  #63 (line in Coconut source)
        def ssStream(self) -> 'StdStream':  #63 (line in Coconut source)
            raise _coconut.NotImplementedError()  #63 (line in Coconut source)
        @_coconut.property  #63 (line in Coconut source)
        def ssCreate(self) -> '_coconut.typing.Callable[[T.Any, Maybe[Handle]], _Created[_coconut_typevar_A_1]]':  #63 (line in Coconut source)
            raise _coconut.NotImplementedError()  #63 (line in Coconut source)
else:  #63 (line in Coconut source)
    class _coconut_data_fields_StreamSpec(_coconut.typing.NamedTuple("StreamSpec", [("ssStream", 'StdStream'), ("ssCreate", '_coconut.typing.Callable[[T.Any, Maybe[Handle]], _Created[_coconut_typevar_A_1]]')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #63 (line in Coconut source)
        __slots__ = ()  #63 (line in Coconut source)
class StreamSpec(_coconut_data_fields_StreamSpec[_coconut_typevar_A_1], _coconut.typing.Generic[_coconut_typevar_A_1]):  #63 (line in Coconut source)
    """
    data StreamSpec (streamType :: StreamType) a
    -- how to connect one of a process's streams, and what that gives:
    --  ssCreate gets the config and any pipe, and returns that and what to do
    --  when the process is done with
    """  #72 (line in Coconut source)
    __slots__ = ()  #63 (line in Coconut source)
    _coconut_is_data = True  #63 (line in Coconut source)
    __match_args__ = ('ssStream', 'ssCreate')  #63 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #63 (line in Coconut source)
    def __eq__(self, other):  #63 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #63 (line in Coconut source)
    def __hash__(self):  #63 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #63 (line in Coconut source)
    if not TYPE_CHECKING:  #63 (line in Coconut source)
        ssStream: StdStream  #63 (line in Coconut source)
        ssCreate: _coconut.typing.Callable[[T.Any, Maybe[Handle]], _Created[_coconut_typevar_A_1]]  #63 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #63 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #63 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #63 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #63 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ssStream, ssCreate,) = _coconut.data_field_getters(2)  #63 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #63 (line in Coconut source)

    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_1], _coconut_typevar_B_0]) -> StreamSpec[_coconut_typevar_B_0]:  #73 (line in Coconut source)
        def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #73 (line in Coconut source)
            if TYPE_CHECKING:  #73 (line in Coconut source)
                h = pc = _coconut.typing.cast(_coconut.typing.Any, None)  #74 (line in Coconut source)
            else:  #73 (line in Coconut source)
                try: h = _coconut_lambda_locals_0['h'] if 'h' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #73 (line in Coconut source)
                except _coconut.NameError: pass  #73 (line in Coconut source)
                try: pc = _coconut_lambda_locals_0['pc'] if 'pc' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[1]()  #73 (line in Coconut source)
                except _coconut.NameError: pass  #73 (line in Coconut source)
            if TYPE_CHECKING:  #73 (line in Coconut source)
                _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([((func(x), cleanup)) for [x, cleanup] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #74 (line in Coconut source)
            else:  #73 (line in Coconut source)
                @_coconut_match_params('1 _coconut_match_arg_0')  #73 (line in Coconut source)
                def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #73 (line in Coconut source)
                    _coconut_match_check_0 = False  #73 (line in Coconut source)
                    if TYPE_CHECKING:  #73 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_sentinel  #73 (line in Coconut source)
                        _coconut_match_set_name_cleanup = _coconut_sentinel  #73 (line in Coconut source)
                        x = _coconut_sentinel  #73 (line in Coconut source)
                        cleanup = _coconut_sentinel  #73 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #73 (line in Coconut source)
                    if _coconut_match_first_arg is not _coconut_sentinel:  #73 (line in Coconut source)
                        _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #73 (line in Coconut source)
                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #73 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #73 (line in Coconut source)
                        _coconut_match_temp_0 = _coconut_match_args[0]  #73 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2):  #73 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_0[0]  #73 (line in Coconut source)
                            _coconut_match_set_name_cleanup = _coconut_match_temp_0[1]  #73 (line in Coconut source)
                            if not _coconut_match_kwargs:  #73 (line in Coconut source)
                                _coconut_match_check_0 = True  #73 (line in Coconut source)
                    if _coconut_match_check_0:  #73 (line in Coconut source)
                        x = _coconut_match_set_name_x  #73 (line in Coconut source)
                        cleanup = _coconut_match_set_name_cleanup  #73 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #73 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'self.ssStream, (pc, h) => self.ssCreate(pc, h).__fmap__(def ((x, cleanup)) => (func(x), cleanup))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #73 (line in Coconut source)
                    if _coconut_match_check_0 is False:  #73 (line in Coconut source)
                        raise _coconut_FunctionMatchError('self.ssStream, (pc, h) => self.ssCreate(pc, h).__fmap__(def ((x, cleanup)) => (func(x), cleanup))', _coconut_match_args, _coconut_match_kwargs)  #73 (line in Coconut source)
                    return (func(x), cleanup)  #74 (line in Coconut source)

            return _coconut_lambda_0  #73 (line in Coconut source)
        return StreamSpec(  #73 (line in Coconut source)
            self.ssStream, lambda pc, h: self.ssCreate(pc, h).__fmap__(((lambda _coconut_lambda_arg_0: ([((func(x), cleanup)) for [x, cleanup] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: h, lambda: pc, ))))))  #74 (line in Coconut source)


    def __repr__(self) -> str:  #77 (line in Coconut source)
        return f"<StreamSpec {self.ssStream}>"  #77 (line in Coconut source)


# Streams:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ssStream', 'ssCreate'))  #77 (line in Coconut source)

_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #83 (line in Coconut source)

def mkStreamSpec(stream: StdStream, create: _coconut.typing.Callable[[T.Any, Maybe[Handle]], _Created[_coconut_typevar_A_2]]) -> StreamSpec[_coconut_typevar_A_2]:  #83 (line in Coconut source)
    """
    mkStreamSpec :: StdStream -> (ProcessConfig () () () -> Maybe Handle -> IO (a, IO ())) -> StreamSpec streamType a
    """  #86 (line in Coconut source)
    return StreamSpec(stream, create)  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkStreamSpec)  #83 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #90 (line in Coconut source)

def mkPipeStreamSpec(create: _coconut.typing.Callable[[T.Any, Handle], _Created[_coconut_typevar_A_3]]) -> StreamSpec[_coconut_typevar_A_3]:  #90 (line in Coconut source)
    """
    mkPipeStreamSpec :: (ProcessConfig () () () -> Handle -> IO (a, IO ())) -> StreamSpec streamType a
    """  #93 (line in Coconut source)
    return StreamSpec(CreatePipe(), lambda pc, h: create(pc, h.x))  # type: ignore  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkPipeStreamSpec)  #90 (line in Coconut source)


def _plain(stream: StdStream, cleanup: IO[T.Any]=pure(())) -> StreamSpec[Unit]:  # type: ignore  #97 (line in Coconut source)
    return StreamSpec(stream, lambda _, _h: IO.__pure__(((), cleanup)))  #98 (line in Coconut source)


#: inherit :: StreamSpec anyStreamType ()
#: -- the stream of this process (the default)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_plain)  # type: ignore  #97 (line in Coconut source)


inherit: StreamSpec[Unit] = _plain(Inherit())  #103 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #103 (line in Coconut source)

#: nullStream :: StreamSpec anyStreamType ()
#: -- nothing to read, or thrown away
nullStream: StreamSpec[Unit] = _plain(NoStream())  #107 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #107 (line in Coconut source)

#: closed :: StreamSpec anyStreamType ()
#: -- (the same as nullStream here, since Python can't start a process without
#: --  the stream)
closed: StreamSpec[Unit] = nullStream  #112 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #112 (line in Coconut source)


@_coconut_tco  #115 (line in Coconut source)
def byteStringInput(bs: bytes) -> StreamSpec[Unit]:  #115 (line in Coconut source)
    """
    byteStringInput :: ByteString -> StreamSpec 'STInput ()
    -- writes bs to the process's input, in another thread
    """  #119 (line in Coconut source)
    return _coconut_tail_call_of(mkPipeStreamSpec)(lambda _, h: (seqM)(forkIO(IO(lambda: _write_all(h, bs))), IO.__pure__(((), IO.__pure__(())))))  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(byteStringInput)  #115 (line in Coconut source)


def _write_all(h: Handle, bs: bytes) -> None:  #123 (line in Coconut source)
# (a process doesn't have to read all of its input)
    try:  #125 (line in Coconut source)
        h.buffer.write(bs)  #126 (line in Coconut source)
    except BrokenPipeError:  #127 (line in Coconut source)
        pass  #128 (line in Coconut source)
    finally:  #129 (line in Coconut source)
        _close(h)  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_write_all)  #123 (line in Coconut source)


def _close(h: Handle) -> Unit:  #133 (line in Coconut source)
    try:  #134 (line in Coconut source)
        h.close()  #135 (line in Coconut source)
    except BrokenPipeError:  #136 (line in Coconut source)
        pass  #137 (line in Coconut source)
    return ()  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_close)  #133 (line in Coconut source)


class ByteStringOutputException(Exception):  #141 (line in Coconut source)
    """
    data ByteStringOutputException = ByteStringOutputException SomeException (ProcessConfig () () ())
    -- reading a process's output failed
    """  #145 (line in Coconut source)


@_coconut_tco  #148 (line in Coconut source)
def _read_output(pc: T.Any, h: Handle) -> _Created[STM[bytes]]:  #148 (line in Coconut source)
    return _coconut_tail_call_of((bind))(newEmptyTMVarIO, (lambda var:  #149 (line in Coconut source)
        ((seqM)(  #151 (line in Coconut source)
        forkIO((bind)(IO(lambda: _read_all(pc, h)), (lambda result: atomically(putTMVar(var, result))))),  #150 (line in Coconut source)
        IO.__pure__(((bind)(readTMVar(var), _coconut_partial(either, throwSTM, STM.__pure__)), IO.__pure__(())))))))  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_output)  #148 (line in Coconut source)


@_coconut_tco  #155 (line in Coconut source)
def _read_all(pc: T.Any, h: Handle) -> Either[Exception, bytes]:  #155 (line in Coconut source)
    try:  #156 (line in Coconut source)
        with h:  #157 (line in Coconut source)
            return Right(h.buffer.read())  #158 (line in Coconut source)
    except Exception as exc:  #159 (line in Coconut source)
        return _coconut_tail_call_of(Left)(ByteStringOutputException(exc, pc))  #160 (line in Coconut source)


#: byteStringOutput :: StreamSpec 'STOutput (STM ByteString)
#: -- reads all of the output, in another thread, for a transaction that waits
#: --  for the end of it
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_all)  #155 (line in Coconut source)


byteStringOutput: StreamSpec[STM[bytes]] = mkPipeStreamSpec(_read_output)  #166 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #166 (line in Coconut source)

#: createPipe :: StreamSpec anyStreamType Handle
#: -- a Handle to write the input to or read the output from
createPipe: StreamSpec[Handle] = mkPipeStreamSpec(lambda _, h: IO.__pure__((h, IO(lambda: _close(h)))))  #170 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #170 (line in Coconut source)


@_coconut_tco  #173 (line in Coconut source)
def useHandleOpen(h: Handle) -> StreamSpec[Unit]:  #173 (line in Coconut source)
    """
    useHandleOpen :: Handle -> StreamSpec anyStreamType ()
    """  #176 (line in Coconut source)
    return _coconut_tail_call_of(_plain)(UseHandle(h))  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(useHandleOpen)  #173 (line in Coconut source)


@_coconut_tco  #180 (line in Coconut source)
def useHandleClose(h: Handle) -> StreamSpec[Unit]:  #180 (line in Coconut source)
    """
    useHandleClose :: Handle -> StreamSpec anyStreamType ()
    -- closes h when the process is done with
    """  #184 (line in Coconut source)
    return _coconut_tail_call_of(_plain)(UseHandle(h), IO(lambda: _close(h)))  #185 (line in Coconut source)


# Configuration:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(useHandleClose)  #180 (line in Coconut source)


_coconut_typevar_I_0 = _coconut.typing.TypeVar("_coconut_typevar_I_0", infer_variance=True)  #191 (line in Coconut source)
_coconut_typevar_O_0 = _coconut.typing.TypeVar("_coconut_typevar_O_0", infer_variance=True)  #191 (line in Coconut source)
_coconut_typevar_E_0 = _coconut.typing.TypeVar("_coconut_typevar_E_0", infer_variance=True)  #191 (line in Coconut source)
if TYPE_CHECKING:  #191 (line in Coconut source)
    class _coconut_data_fields_ProcessConfig(_coconut.typing.Tuple['CreateProcess', 'StreamSpec[_coconut_typevar_I_0]', 'StreamSpec[_coconut_typevar_O_0]', 'StreamSpec[_coconut_typevar_E_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_E_0]):  #191 (line in Coconut source)
        __match_args__ = ('pcProcess', 'pcStdin', 'pcStdout', 'pcStderr')  #191 (line in Coconut source)
        def __new__(cls,  #191 (line in Coconut source)
            pcProcess: 'CreateProcess',  #192 (line in Coconut source)
            pcStdin: 'StreamSpec[_coconut_typevar_I_0]',  #193 (line in Coconut source)
            pcStdout: 'StreamSpec[_coconut_typevar_O_0]',  #194 (line in Coconut source)
            pcStderr: 'StreamSpec[_coconut_typevar_E_0]'):  #195 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #191 (line in Coconut source)
        @_coconut.property  #191 (line in Coconut source)
        def pcProcess(self) -> 'CreateProcess':  #191 (line in Coconut source)
            raise _coconut.NotImplementedError()  #191 (line in Coconut source)
        @_coconut.property  #191 (line in Coconut source)
        def pcStdin(self) -> 'StreamSpec[_coconut_typevar_I_0]':  #191 (line in Coconut source)
            raise _coconut.NotImplementedError()  #191 (line in Coconut source)
        @_coconut.property  #191 (line in Coconut source)
        def pcStdout(self) -> 'StreamSpec[_coconut_typevar_O_0]':  #191 (line in Coconut source)
            raise _coconut.NotImplementedError()  #191 (line in Coconut source)
        @_coconut.property  #191 (line in Coconut source)
        def pcStderr(self) -> 'StreamSpec[_coconut_typevar_E_0]':  #191 (line in Coconut source)
            raise _coconut.NotImplementedError()  #191 (line in Coconut source)
else:  #191 (line in Coconut source)
    class _coconut_data_fields_ProcessConfig(_coconut.typing.NamedTuple("ProcessConfig", [("pcProcess", 'CreateProcess'), ("pcStdin", 'StreamSpec[_coconut_typevar_I_0]'), ("pcStdout", 'StreamSpec[_coconut_typevar_O_0]'), ("pcStderr", 'StreamSpec[_coconut_typevar_E_0]')]), _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_E_0]):  #191 (line in Coconut source)
        __slots__ = ()  #191 (line in Coconut source)
class ProcessConfig(_coconut_data_fields_ProcessConfig[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_E_0], _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_E_0]):  #191 (line in Coconut source)
    """
    data ProcessConfig stdin stdout stderr
    -- what to run and how, where the parameters are what getStdin, getStdout,
    --  and getStderr give
    """  #201 (line in Coconut source)
    __slots__ = ()  #191 (line in Coconut source)
    _coconut_is_data = True  #191 (line in Coconut source)
    __match_args__ = ('pcProcess', 'pcStdin', 'pcStdout', 'pcStderr')  #191 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #191 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #191 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #191 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #191 (line in Coconut source)
    def __eq__(self, other):  #191 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #191 (line in Coconut source)
    def __hash__(self):  #191 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #191 (line in Coconut source)
    if not TYPE_CHECKING:  #191 (line in Coconut source)
        pcProcess: CreateProcess  #191 (line in Coconut source)
        pcStdin: StreamSpec[_coconut_typevar_I_0]  #191 (line in Coconut source)
        pcStdout: StreamSpec[_coconut_typevar_O_0]  #191 (line in Coconut source)
        pcStderr: StreamSpec[_coconut_typevar_E_0]  #191 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #191 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #191 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #191 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #191 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (pcProcess, pcStdin, pcStdout, pcStderr,) = _coconut.data_field_getters(4)  #191 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #191 (line in Coconut source)

    @_coconut_tco  #202 (line in Coconut source)
    def __repr__(self) -> str:  #202 (line in Coconut source)
        return _coconut_tail_call_of(_described)(self.pcProcess)  #202 (line in Coconut source)


    def __show__(self) -> str:  #204 (line in Coconut source)
        return repr(self)  #204 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('pcProcess', 'pcStdin', 'pcStdout', 'pcStderr'))  #204 (line in Coconut source)

def _described(cp: CreateProcess) -> str:  #207 (line in Coconut source)
    _coconut_where_command_0 = (  #209 (line in Coconut source)
        f"Shell command: {cp.cmdspec.command}" if (isinstance)(cp.cmdspec, ShellCommand)  #210 (line in Coconut source)
        else "Raw command: " + " ".join(map(_escaped, [cp.cmdspec.executable, *cp.cmdspec.args])))  #211 (line in Coconut source)
    _coconut_where_where__0 = [f"Run from: {cp.cwd.x}",] if (isinstance)(cp.cwd, Just) else []  #213 (line in Coconut source)
    _coconut_where_env_0 = (  #214 (line in Coconut source)
        ["Modified environment:", *(f"{k}={v}" for k, v in dict(cp.env.x).items())]  #215 (line in Coconut source)
        if (isinstance)(cp.env, Just)  #216 (line in Coconut source)
        else [])  #217 (line in Coconut source)


    return "\n".join([_coconut_where_command_0, *_coconut_where_where__0, *_coconut_where_env_0, ""])  #208 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_described)  #207 (line in Coconut source)


def _escaped(arg: str) -> str:  #221 (line in Coconut source)
    return (arg if arg and not set(arg) & set(" \\\"'") else '"' + arg.replace("\\", "\\\\").replace('"', '\\"') + '"')  #222 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_escaped)  #221 (line in Coconut source)


def proc(executable: str, args: _coconut.typing.Iterable[str]) -> ProcessConfig[Unit, Unit, Unit]:  #226 (line in Coconut source)
    """
    proc :: FilePath -> [String] -> ProcessConfig () () ()
    """  #229 (line in Coconut source)
    return ProcessConfig(_P.proc(executable, args), inherit, inherit, inherit)  #230 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(proc)  #226 (line in Coconut source)


def shell(command: str) -> ProcessConfig[Unit, Unit, Unit]:  #233 (line in Coconut source)
    """
    shell :: String -> ProcessConfig () () ()
    """  #236 (line in Coconut source)
    return ProcessConfig(_P.shell(command), inherit, inherit, inherit)  #237 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shell)  #233 (line in Coconut source)


if TYPE_CHECKING:  #240 (line in Coconut source)
    @_coconut_tco  #240 (line in Coconut source)
    def _config(pc: T.Any) -> ProcessConfig[T.Any, T.Any, T.Any]:  #240 (line in Coconut source)
        """The config that a str is, as in Haskell's IsString instance."""  #240 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #240 (line in Coconut source)
else:  #240 (line in Coconut source)
    @_coconut_tco  #240 (line in Coconut source)
    @_coconut_match_params('0 pc', {"pc": 'T.Any', "return": 'ProcessConfig[T.Any, T.Any, T.Any]'})  #241 (line in Coconut source)
    def _config(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #240 (line in Coconut source)
        """The config that a str is, as in Haskell's IsString instance."""  #240 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #240 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #240 (line in Coconut source)

        if TYPE_CHECKING:  #240 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #240 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #240 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #240 (line in Coconut source)
        if not _coconut_match_check_1:  #243 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #243 (line in Coconut source)
            if TYPE_CHECKING:  #243 (line in Coconut source)
                _coconut_match_set_name_pc = _coconut_sentinel  #243 (line in Coconut source)
                pc = _coconut_sentinel  #243 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("pc" in _coconut_match_kwargs)):  #243 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("pc")  #243 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_1, str):  #243 (line in Coconut source)
                    _coconut_match_set_name_pc = _coconut_match_temp_1  #243 (line in Coconut source)
                    if not _coconut_match_kwargs:  #243 (line in Coconut source)
                        _coconut_match_check_1 = True  #243 (line in Coconut source)
            if _coconut_match_check_1:  #243 (line in Coconut source)
                pc = _coconut_match_set_name_pc  #243 (line in Coconut source)
                if " " in pc:  #243 (line in Coconut source)

                    return _coconut_tail_call_of(shell)(pc)  #243 (line in Coconut source)
                else:  #243 (line in Coconut source)
                    _coconut_match_check_1 = False  #243 (line in Coconut source)

        if not _coconut_match_check_1:  #244 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #244 (line in Coconut source)
            if TYPE_CHECKING:  #244 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #244 (line in Coconut source)
                _coconut_match_set_name_pc = _coconut_sentinel  #244 (line in Coconut source)
                pc = _coconut_sentinel  #244 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("pc" in _coconut_match_kwargs)):  #244 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("pc")  #244 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_2, str):  #244 (line in Coconut source)
                    _coconut_match_set_name_pc = _coconut_match_temp_2  #244 (line in Coconut source)
                    if not _coconut_match_kwargs:  #244 (line in Coconut source)
                        _coconut_match_check_1 = True  #244 (line in Coconut source)
            if _coconut_match_check_1:  #244 (line in Coconut source)
                pc = _coconut_match_set_name_pc  #244 (line in Coconut source)

                return _coconut_tail_call_of(proc)(pc, [])  #244 (line in Coconut source)

        if not _coconut_match_check_1:  #245 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #245 (line in Coconut source)
            if TYPE_CHECKING:  #245 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #245 (line in Coconut source)
                _coconut_match_set_name_pc = _coconut_sentinel  #245 (line in Coconut source)
                pc = _coconut_sentinel  #245 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("pc" in _coconut_match_kwargs)):  #245 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("pc")  #245 (line in Coconut source)
                _coconut_match_set_name_pc = _coconut_match_temp_3  #245 (line in Coconut source)
                if not _coconut_match_kwargs:  #245 (line in Coconut source)
                    _coconut_match_check_1 = True  #245 (line in Coconut source)
            if _coconut_match_check_1:  #245 (line in Coconut source)
                pc = _coconut_match_set_name_pc  #245 (line in Coconut source)

                return pc  #245 (line in Coconut source)



        if _coconut_match_check_1 is False:  #240 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _config:', _coconut_match_args, _coconut_match_kwargs)  #240 (line in Coconut source)




if TYPE_CHECKING:  #248 (line in Coconut source)
    @_coconut_tco  #248 (line in Coconut source)
    def _input_spec(spec: T.Any) -> StreamSpec[T.Any]:  #248 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #248 (line in Coconut source)
else:  #248 (line in Coconut source)
    @_coconut_tco  #248 (line in Coconut source)
    @_coconut_match_params('0 spec', {"spec": 'T.Any', "return": 'StreamSpec[T.Any]'})  #249 (line in Coconut source)
    def _input_spec(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #248 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #248 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #248 (line in Coconut source)

        if TYPE_CHECKING:  #248 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #248 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #248 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #248 (line in Coconut source)
        if not _coconut_match_check_2:  #250 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #250 (line in Coconut source)
            if TYPE_CHECKING:  #250 (line in Coconut source)
                _coconut_match_set_name_spec = _coconut_sentinel  #250 (line in Coconut source)
                spec = _coconut_sentinel  #250 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("spec" in _coconut_match_kwargs)):  #250 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("spec")  #250 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_4, str):  #250 (line in Coconut source)
                    _coconut_match_set_name_spec = _coconut_match_temp_4  #250 (line in Coconut source)
                    if not _coconut_match_kwargs:  #250 (line in Coconut source)
                        _coconut_match_check_2 = True  #250 (line in Coconut source)
            if _coconut_match_check_2:  #250 (line in Coconut source)
                spec = _coconut_match_set_name_spec  #250 (line in Coconut source)

                return _coconut_tail_call_of(byteStringInput)(spec.encode())  #250 (line in Coconut source)

        if not _coconut_match_check_2:  #251 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #251 (line in Coconut source)
            if TYPE_CHECKING:  #251 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #251 (line in Coconut source)
                _coconut_match_set_name_spec = _coconut_sentinel  #251 (line in Coconut source)
                spec = _coconut_sentinel  #251 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("spec" in _coconut_match_kwargs)):  #251 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("spec")  #251 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_5, bytes):  #251 (line in Coconut source)
                    _coconut_match_set_name_spec = _coconut_match_temp_5  #251 (line in Coconut source)
                    if not _coconut_match_kwargs:  #251 (line in Coconut source)
                        _coconut_match_check_2 = True  #251 (line in Coconut source)
            if _coconut_match_check_2:  #251 (line in Coconut source)
                spec = _coconut_match_set_name_spec  #251 (line in Coconut source)

                return _coconut_tail_call_of(byteStringInput)(spec)  #251 (line in Coconut source)

        if not _coconut_match_check_2:  #252 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #252 (line in Coconut source)
            if TYPE_CHECKING:  #252 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #252 (line in Coconut source)
                _coconut_match_set_name_spec = _coconut_sentinel  #252 (line in Coconut source)
                spec = _coconut_sentinel  #252 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("spec" in _coconut_match_kwargs)):  #252 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("spec")  #252 (line in Coconut source)
                _coconut_match_set_name_spec = _coconut_match_temp_6  #252 (line in Coconut source)
                if not _coconut_match_kwargs:  #252 (line in Coconut source)
                    _coconut_match_check_2 = True  #252 (line in Coconut source)
            if _coconut_match_check_2:  #252 (line in Coconut source)
                spec = _coconut_match_set_name_spec  #252 (line in Coconut source)

                return spec  #252 (line in Coconut source)



        if _coconut_match_check_2 is False:  #248 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _input_spec:', _coconut_match_args, _coconut_match_kwargs)  #248 (line in Coconut source)




_coconut_typevar_I_1 = _coconut.typing.TypeVar("_coconut_typevar_I_1", infer_variance=True)  #255 (line in Coconut source)
_coconut_typevar_O_1 = _coconut.typing.TypeVar("_coconut_typevar_O_1", infer_variance=True)  #255 (line in Coconut source)
_coconut_typevar_E_1 = _coconut.typing.TypeVar("_coconut_typevar_E_1", infer_variance=True)  #255 (line in Coconut source)

@_coconut_tco  #255 (line in Coconut source)
def setStdin(  #255 (line in Coconut source)
    spec: _coconut.typing.Union[StreamSpec[_coconut_typevar_I_1], str, bytes], pc: _coconut.typing.Union[ProcessConfig[T.Any, _coconut_typevar_O_1, _coconut_typevar_E_1], str]  #256 (line in Coconut source)
    ) -> ProcessConfig[_coconut_typevar_I_1, _coconut_typevar_O_1, _coconut_typevar_E_1]:  #257 (line in Coconut source)
    """
    setStdin :: StreamSpec 'STInput stdin -> ProcessConfig stdin0 stdout stderr -> ProcessConfig stdin stdout stderr
    -- (text or bytes are a byteStringInput)
    """  #261 (line in Coconut source)
    return _coconut_tail_call_of(_config(pc)._replace)(pcStdin=_input_spec(spec))  #262 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setStdin)  #255 (line in Coconut source)


_coconut_typevar_I_2 = _coconut.typing.TypeVar("_coconut_typevar_I_2", infer_variance=True)  #265 (line in Coconut source)
_coconut_typevar_O_2 = _coconut.typing.TypeVar("_coconut_typevar_O_2", infer_variance=True)  #265 (line in Coconut source)
_coconut_typevar_E_2 = _coconut.typing.TypeVar("_coconut_typevar_E_2", infer_variance=True)  #265 (line in Coconut source)

@_coconut_tco  #265 (line in Coconut source)
def setStdout(spec: StreamSpec[_coconut_typevar_O_2], pc: _coconut.typing.Union[ProcessConfig[_coconut_typevar_I_2, T.Any, _coconut_typevar_E_2], str]) -> ProcessConfig[_coconut_typevar_I_2, _coconut_typevar_O_2, _coconut_typevar_E_2]:  #265 (line in Coconut source)
    """
    setStdout :: StreamSpec 'STOutput stdout -> ProcessConfig stdin stdout0 stderr -> ProcessConfig stdin stdout stderr
    """  #268 (line in Coconut source)
    return _coconut_tail_call_of(_config(pc)._replace)(pcStdout=spec)  #269 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setStdout)  #265 (line in Coconut source)


_coconut_typevar_I_3 = _coconut.typing.TypeVar("_coconut_typevar_I_3", infer_variance=True)  #272 (line in Coconut source)
_coconut_typevar_O_3 = _coconut.typing.TypeVar("_coconut_typevar_O_3", infer_variance=True)  #272 (line in Coconut source)
_coconut_typevar_E_3 = _coconut.typing.TypeVar("_coconut_typevar_E_3", infer_variance=True)  #272 (line in Coconut source)

@_coconut_tco  #272 (line in Coconut source)
def setStderr(spec: StreamSpec[_coconut_typevar_E_3], pc: _coconut.typing.Union[ProcessConfig[_coconut_typevar_I_3, _coconut_typevar_O_3, T.Any], str]) -> ProcessConfig[_coconut_typevar_I_3, _coconut_typevar_O_3, _coconut_typevar_E_3]:  #272 (line in Coconut source)
    """
    setStderr :: StreamSpec 'STOutput stderr -> ProcessConfig stdin stdout stderr0 -> ProcessConfig stdin stdout stderr
    """  #275 (line in Coconut source)
    return _coconut_tail_call_of(_config(pc)._replace)(pcStderr=spec)  #276 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setStderr)  #272 (line in Coconut source)


_coconut_typevar_I_4 = _coconut.typing.TypeVar("_coconut_typevar_I_4", infer_variance=True)  #279 (line in Coconut source)
_coconut_typevar_O_4 = _coconut.typing.TypeVar("_coconut_typevar_O_4", infer_variance=True)  #279 (line in Coconut source)
_coconut_typevar_E_4 = _coconut.typing.TypeVar("_coconut_typevar_E_4", infer_variance=True)  #279 (line in Coconut source)

@_coconut_tco  #279 (line in Coconut source)
def _set(pc: _coconut.typing.Union[ProcessConfig[_coconut_typevar_I_4, _coconut_typevar_O_4, _coconut_typevar_E_4], str], **fields: T.Any) -> ProcessConfig[_coconut_typevar_I_4, _coconut_typevar_O_4, _coconut_typevar_E_4]:  #279 (line in Coconut source)
    _coconut_where_config_0 = _config(pc)  #281 (line in Coconut source)


    return _coconut_tail_call_of(_coconut_where_config_0._replace)(pcProcess=_coconut_where_config_0.pcProcess._replace(**fields))  #280 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_set)  #279 (line in Coconut source)


_coconut_typevar_I_5 = _coconut.typing.TypeVar("_coconut_typevar_I_5", infer_variance=True)  #284 (line in Coconut source)
_coconut_typevar_O_5 = _coconut.typing.TypeVar("_coconut_typevar_O_5", infer_variance=True)  #284 (line in Coconut source)
_coconut_typevar_E_5 = _coconut.typing.TypeVar("_coconut_typevar_E_5", infer_variance=True)  #284 (line in Coconut source)

@_coconut_tco  #284 (line in Coconut source)
def setWorkingDir(path: str, pc: _coconut.typing.Union[ProcessConfig[_coconut_typevar_I_5, _coconut_typevar_O_5, _coconut_typevar_E_5], str]) -> ProcessConfig[_coconut_typevar_I_5, _coconut_typevar_O_5, _coconut_typevar_E_5]:  #284 (line in Coconut source)
    """
    setWorkingDir :: FilePath -> ProcessConfig stdin stdout stderr -> ProcessConfig stdin stdout stderr
    """  #287 (line in Coconut source)
    return _coconut_tail_call_of(_set)(pc, cwd=Just(path))  #288 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setWorkingDir)  #284 (line in Coconut source)


_coconut_typevar_I_6 = _coconut.typing.TypeVar("_coconut_typevar_I_6", infer_variance=True)  #291 (line in Coconut source)
_coconut_typevar_O_6 = _coconut.typing.TypeVar("_coconut_typevar_O_6", infer_variance=True)  #291 (line in Coconut source)
_coconut_typevar_E_6 = _coconut.typing.TypeVar("_coconut_typevar_E_6", infer_variance=True)  #291 (line in Coconut source)

@_coconut_tco  #291 (line in Coconut source)
def setWorkingDirInherit(pc: ProcessConfig[_coconut_typevar_I_6, _coconut_typevar_O_6, _coconut_typevar_E_6]) -> ProcessConfig[_coconut_typevar_I_6, _coconut_typevar_O_6, _coconut_typevar_E_6]:  #291 (line in Coconut source)
    """
    setWorkingDirInherit :: ProcessConfig stdin stdout stderr -> ProcessConfig stdin stdout stderr
    """  #294 (line in Coconut source)
    return _coconut_tail_call_of(_set)(pc, cwd=nothing)  #295 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setWorkingDirInherit)  #291 (line in Coconut source)


_coconut_typevar_I_7 = _coconut.typing.TypeVar("_coconut_typevar_I_7", infer_variance=True)  #298 (line in Coconut source)
_coconut_typevar_O_7 = _coconut.typing.TypeVar("_coconut_typevar_O_7", infer_variance=True)  #298 (line in Coconut source)
_coconut_typevar_E_7 = _coconut.typing.TypeVar("_coconut_typevar_E_7", infer_variance=True)  #298 (line in Coconut source)

@_coconut_tco  #298 (line in Coconut source)
def setEnv(env: T.Any, pc: _coconut.typing.Union[ProcessConfig[_coconut_typevar_I_7, _coconut_typevar_O_7, _coconut_typevar_E_7], str]) -> ProcessConfig[_coconut_typevar_I_7, _coconut_typevar_O_7, _coconut_typevar_E_7]:  #298 (line in Coconut source)
    """
    setEnv :: [(String, String)] -> ProcessConfig stdin stdout stderr -> ProcessConfig stdin stdout stderr
    -- all of the environment, as pairs or a dict
    """  #302 (line in Coconut source)
    return _coconut_tail_call_of(_set)(pc, env=Just(env))  #303 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setEnv)  #298 (line in Coconut source)


_coconut_typevar_I_8 = _coconut.typing.TypeVar("_coconut_typevar_I_8", infer_variance=True)  #306 (line in Coconut source)
_coconut_typevar_O_8 = _coconut.typing.TypeVar("_coconut_typevar_O_8", infer_variance=True)  #306 (line in Coconut source)
_coconut_typevar_E_8 = _coconut.typing.TypeVar("_coconut_typevar_E_8", infer_variance=True)  #306 (line in Coconut source)

@_coconut_tco  #306 (line in Coconut source)
def setEnvInherit(pc: ProcessConfig[_coconut_typevar_I_8, _coconut_typevar_O_8, _coconut_typevar_E_8]) -> ProcessConfig[_coconut_typevar_I_8, _coconut_typevar_O_8, _coconut_typevar_E_8]:  #306 (line in Coconut source)
    """
    setEnvInherit :: ProcessConfig stdin stdout stderr -> ProcessConfig stdin stdout stderr
    """  #309 (line in Coconut source)
    return _coconut_tail_call_of(_set)(pc, env=nothing)  #310 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setEnvInherit)  #306 (line in Coconut source)


_coconut_typevar_I_9 = _coconut.typing.TypeVar("_coconut_typevar_I_9", infer_variance=True)  #313 (line in Coconut source)
_coconut_typevar_O_9 = _coconut.typing.TypeVar("_coconut_typevar_O_9", infer_variance=True)  #313 (line in Coconut source)
_coconut_typevar_E_9 = _coconut.typing.TypeVar("_coconut_typevar_E_9", infer_variance=True)  #313 (line in Coconut source)

@_coconut_tco  #313 (line in Coconut source)
def setCloseFds(x: bool, pc: _coconut.typing.Union[ProcessConfig[_coconut_typevar_I_9, _coconut_typevar_O_9, _coconut_typevar_E_9], str]) -> ProcessConfig[_coconut_typevar_I_9, _coconut_typevar_O_9, _coconut_typevar_E_9]:  #313 (line in Coconut source)
    """
    setCloseFds :: Bool -> ProcessConfig stdin stdout stderr -> ProcessConfig stdin stdout stderr
    """  #316 (line in Coconut source)
    return _coconut_tail_call_of(_set)(pc, close_fds=x)  #317 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setCloseFds)  #313 (line in Coconut source)


_coconut_typevar_I_10 = _coconut.typing.TypeVar("_coconut_typevar_I_10", infer_variance=True)  #320 (line in Coconut source)
_coconut_typevar_O_10 = _coconut.typing.TypeVar("_coconut_typevar_O_10", infer_variance=True)  #320 (line in Coconut source)
_coconut_typevar_E_10 = _coconut.typing.TypeVar("_coconut_typevar_E_10", infer_variance=True)  #320 (line in Coconut source)

@_coconut_tco  #320 (line in Coconut source)
def setCreateGroup(x: bool, pc: _coconut.typing.Union[ProcessConfig[_coconut_typevar_I_10, _coconut_typevar_O_10, _coconut_typevar_E_10], str]) -> ProcessConfig[_coconut_typevar_I_10, _coconut_typevar_O_10, _coconut_typevar_E_10]:  #320 (line in Coconut source)
    """
    setCreateGroup :: Bool -> ProcessConfig stdin stdout stderr -> ProcessConfig stdin stdout stderr
    """  #323 (line in Coconut source)
    return _coconut_tail_call_of(_set)(pc, create_group=x)  #324 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setCreateGroup)  #320 (line in Coconut source)


_coconut_typevar_I_11 = _coconut.typing.TypeVar("_coconut_typevar_I_11", infer_variance=True)  #327 (line in Coconut source)
_coconut_typevar_O_11 = _coconut.typing.TypeVar("_coconut_typevar_O_11", infer_variance=True)  #327 (line in Coconut source)
_coconut_typevar_E_11 = _coconut.typing.TypeVar("_coconut_typevar_E_11", infer_variance=True)  #327 (line in Coconut source)

@_coconut_tco  #327 (line in Coconut source)
def setNewSession(x: bool, pc: _coconut.typing.Union[ProcessConfig[_coconut_typevar_I_11, _coconut_typevar_O_11, _coconut_typevar_E_11], str]) -> ProcessConfig[_coconut_typevar_I_11, _coconut_typevar_O_11, _coconut_typevar_E_11]:  #327 (line in Coconut source)
    """
    setNewSession :: Bool -> ProcessConfig stdin stdout stderr -> ProcessConfig stdin stdout stderr
    """  #330 (line in Coconut source)
    return _coconut_tail_call_of(_set)(pc, new_session=x)  #331 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setNewSession)  #327 (line in Coconut source)


_coconut_typevar_I_12 = _coconut.typing.TypeVar("_coconut_typevar_I_12", infer_variance=True)  #334 (line in Coconut source)
_coconut_typevar_O_12 = _coconut.typing.TypeVar("_coconut_typevar_O_12", infer_variance=True)  #334 (line in Coconut source)
_coconut_typevar_E_12 = _coconut.typing.TypeVar("_coconut_typevar_E_12", infer_variance=True)  #334 (line in Coconut source)

@_coconut_tco  #334 (line in Coconut source)
def setChildGroup(group: int, pc: _coconut.typing.Union[ProcessConfig[_coconut_typevar_I_12, _coconut_typevar_O_12, _coconut_typevar_E_12], str]) -> ProcessConfig[_coconut_typevar_I_12, _coconut_typevar_O_12, _coconut_typevar_E_12]:  #334 (line in Coconut source)
    """
    setChildGroup :: GroupID -> ProcessConfig stdin stdout stderr -> ProcessConfig stdin stdout stderr
    """  #337 (line in Coconut source)
    return _coconut_tail_call_of(_set)(pc, child_group=Just(group))  #338 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setChildGroup)  #334 (line in Coconut source)


_coconut_typevar_I_13 = _coconut.typing.TypeVar("_coconut_typevar_I_13", infer_variance=True)  #341 (line in Coconut source)
_coconut_typevar_O_13 = _coconut.typing.TypeVar("_coconut_typevar_O_13", infer_variance=True)  #341 (line in Coconut source)
_coconut_typevar_E_13 = _coconut.typing.TypeVar("_coconut_typevar_E_13", infer_variance=True)  #341 (line in Coconut source)

@_coconut_tco  #341 (line in Coconut source)
def setChildGroupInherit(pc: ProcessConfig[_coconut_typevar_I_13, _coconut_typevar_O_13, _coconut_typevar_E_13]) -> ProcessConfig[_coconut_typevar_I_13, _coconut_typevar_O_13, _coconut_typevar_E_13]:  #341 (line in Coconut source)
    """
    setChildGroupInherit :: ProcessConfig stdin stdout stderr -> ProcessConfig stdin stdout stderr
    """  #344 (line in Coconut source)
    return _coconut_tail_call_of(_set)(pc, child_group=nothing)  #345 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setChildGroupInherit)  #341 (line in Coconut source)


_coconut_typevar_I_14 = _coconut.typing.TypeVar("_coconut_typevar_I_14", infer_variance=True)  #348 (line in Coconut source)
_coconut_typevar_O_14 = _coconut.typing.TypeVar("_coconut_typevar_O_14", infer_variance=True)  #348 (line in Coconut source)
_coconut_typevar_E_14 = _coconut.typing.TypeVar("_coconut_typevar_E_14", infer_variance=True)  #348 (line in Coconut source)

@_coconut_tco  #348 (line in Coconut source)
def setChildUser(user: int, pc: _coconut.typing.Union[ProcessConfig[_coconut_typevar_I_14, _coconut_typevar_O_14, _coconut_typevar_E_14], str]) -> ProcessConfig[_coconut_typevar_I_14, _coconut_typevar_O_14, _coconut_typevar_E_14]:  #348 (line in Coconut source)
    """
    setChildUser :: UserID -> ProcessConfig stdin stdout stderr -> ProcessConfig stdin stdout stderr
    """  #351 (line in Coconut source)
    return _coconut_tail_call_of(_set)(pc, child_user=Just(user))  #352 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setChildUser)  #348 (line in Coconut source)


_coconut_typevar_I_15 = _coconut.typing.TypeVar("_coconut_typevar_I_15", infer_variance=True)  #355 (line in Coconut source)
_coconut_typevar_O_15 = _coconut.typing.TypeVar("_coconut_typevar_O_15", infer_variance=True)  #355 (line in Coconut source)
_coconut_typevar_E_15 = _coconut.typing.TypeVar("_coconut_typevar_E_15", infer_variance=True)  #355 (line in Coconut source)

@_coconut_tco  #355 (line in Coconut source)
def setChildUserInherit(pc: ProcessConfig[_coconut_typevar_I_15, _coconut_typevar_O_15, _coconut_typevar_E_15]) -> ProcessConfig[_coconut_typevar_I_15, _coconut_typevar_O_15, _coconut_typevar_E_15]:  #355 (line in Coconut source)
    """
    setChildUserInherit :: ProcessConfig stdin stdout stderr -> ProcessConfig stdin stdout stderr
    """  #358 (line in Coconut source)
    return _coconut_tail_call_of(_set)(pc, child_user=nothing)  #359 (line in Coconut source)


# Processes:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setChildUserInherit)  #355 (line in Coconut source)


_coconut_typevar_I_16 = _coconut.typing.TypeVar("_coconut_typevar_I_16", infer_variance=True)  #365 (line in Coconut source)
_coconut_typevar_O_16 = _coconut.typing.TypeVar("_coconut_typevar_O_16", infer_variance=True)  #365 (line in Coconut source)
_coconut_typevar_E_16 = _coconut.typing.TypeVar("_coconut_typevar_E_16", infer_variance=True)  #365 (line in Coconut source)
if TYPE_CHECKING:  #365 (line in Coconut source)
    class _coconut_data_fields_Process(_coconut.typing.Tuple['ProcessConfig[T.Any, T.Any, T.Any]', '_coconut_typevar_I_16', '_coconut_typevar_O_16', '_coconut_typevar_E_16', 'ProcessHandle', 'TMVar[ExitCode]', 'IO[T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_I_16, _coconut_typevar_O_16, _coconut_typevar_E_16]):  #365 (line in Coconut source)
        __match_args__ = ('processConfig', 'processStdin', 'processStdout', 'processStderr', 'unsafeProcessHandle', 'processExitCode', 'processCleanup')  #365 (line in Coconut source)
        def __new__(cls,  #365 (line in Coconut source)
            processConfig: 'ProcessConfig[T.Any, T.Any, T.Any]',  #366 (line in Coconut source)
            processStdin: '_coconut_typevar_I_16',  #367 (line in Coconut source)
            processStdout: '_coconut_typevar_O_16',  #368 (line in Coconut source)
            processStderr: '_coconut_typevar_E_16',  #369 (line in Coconut source)
            unsafeProcessHandle: 'ProcessHandle',  #370 (line in Coconut source)
            processExitCode: 'TMVar[ExitCode]',  #371 (line in Coconut source)
            processCleanup: 'IO[T.Any]'):  #372 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #365 (line in Coconut source)
        @_coconut.property  #365 (line in Coconut source)
        def processConfig(self) -> 'ProcessConfig[T.Any, T.Any, T.Any]':  #365 (line in Coconut source)
            raise _coconut.NotImplementedError()  #365 (line in Coconut source)
        @_coconut.property  #365 (line in Coconut source)
        def processStdin(self) -> '_coconut_typevar_I_16':  #365 (line in Coconut source)
            raise _coconut.NotImplementedError()  #365 (line in Coconut source)
        @_coconut.property  #365 (line in Coconut source)
        def processStdout(self) -> '_coconut_typevar_O_16':  #365 (line in Coconut source)
            raise _coconut.NotImplementedError()  #365 (line in Coconut source)
        @_coconut.property  #365 (line in Coconut source)
        def processStderr(self) -> '_coconut_typevar_E_16':  #365 (line in Coconut source)
            raise _coconut.NotImplementedError()  #365 (line in Coconut source)
        @_coconut.property  #365 (line in Coconut source)
        def unsafeProcessHandle(self) -> 'ProcessHandle':  #365 (line in Coconut source)
            raise _coconut.NotImplementedError()  #365 (line in Coconut source)
        @_coconut.property  #365 (line in Coconut source)
        def processExitCode(self) -> 'TMVar[ExitCode]':  #365 (line in Coconut source)
            raise _coconut.NotImplementedError()  #365 (line in Coconut source)
        @_coconut.property  #365 (line in Coconut source)
        def processCleanup(self) -> 'IO[T.Any]':  #365 (line in Coconut source)
            raise _coconut.NotImplementedError()  #365 (line in Coconut source)
else:  #365 (line in Coconut source)
    class _coconut_data_fields_Process(_coconut.typing.NamedTuple("Process", [("processConfig", 'ProcessConfig[T.Any, T.Any, T.Any]'), ("processStdin", '_coconut_typevar_I_16'), ("processStdout", '_coconut_typevar_O_16'), ("processStderr", '_coconut_typevar_E_16'), ("unsafeProcessHandle", 'ProcessHandle'), ("processExitCode", 'TMVar[ExitCode]'), ("processCleanup", 'IO[T.Any]')]), _coconut.typing.Generic[_coconut_typevar_I_16, _coconut_typevar_O_16, _coconut_typevar_E_16]):  #365 (line in Coconut source)
        __slots__ = ()  #365 (line in Coconut source)
class Process(_coconut_data_fields_Process[_coconut_typevar_I_16, _coconut_typevar_O_16, _coconut_typevar_E_16], _coconut.typing.Generic[_coconut_typevar_I_16, _coconut_typevar_O_16, _coconut_typevar_E_16]):  #365 (line in Coconut source)
    """
    data Process stdin stdout stderr
    -- a process that's been started
    """  #377 (line in Coconut source)
    __slots__ = ()  #365 (line in Coconut source)
    _coconut_is_data = True  #365 (line in Coconut source)
    __match_args__ = ('processConfig', 'processStdin', 'processStdout', 'processStderr', 'unsafeProcessHandle', 'processExitCode', 'processCleanup')  #365 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #365 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #365 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #365 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #365 (line in Coconut source)
    def __eq__(self, other):  #365 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #365 (line in Coconut source)
    def __hash__(self):  #365 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #365 (line in Coconut source)
    if not TYPE_CHECKING:  #365 (line in Coconut source)
        processConfig: ProcessConfig[T.Any, T.Any, T.Any]  #365 (line in Coconut source)
        processStdin: _coconut_typevar_I_16  #365 (line in Coconut source)
        processStdout: _coconut_typevar_O_16  #365 (line in Coconut source)
        processStderr: _coconut_typevar_E_16  #365 (line in Coconut source)
        unsafeProcessHandle: ProcessHandle  #365 (line in Coconut source)
        processExitCode: TMVar[ExitCode]  #365 (line in Coconut source)
        processCleanup: IO[T.Any]  #365 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #365 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #365 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #365 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #365 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (processConfig, processStdin, processStdout, processStderr, unsafeProcessHandle, processExitCode, processCleanup,) = _coconut.data_field_getters(7)  #365 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #365 (line in Coconut source)

    def __repr__(self) -> str:  #378 (line in Coconut source)
        return f"<Process {self.unsafeProcessHandle.popen.pid}>"  #378 (line in Coconut source)


#: unsafeProcessHandle :: Process stdin stdout stderr -> ProcessHandle

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('processConfig', 'processStdin', 'processStdout', 'processStderr', 'unsafeProcessHandle', 'processExitCode', 'processCleanup'))  #378 (line in Coconut source)

unsafeProcessHandle = ((lambda _coconut_obj: _coconut_obj.unsafeProcessHandle) if TYPE_CHECKING else _coconut.operator.attrgetter("unsafeProcessHandle"))  #382 (line in Coconut source)


_coconut_typevar_I_17 = _coconut.typing.TypeVar("_coconut_typevar_I_17", infer_variance=True)  #385 (line in Coconut source)

def getStdin(p: Process[_coconut_typevar_I_17, T.Any, T.Any]) -> _coconut_typevar_I_17:  #385 (line in Coconut source)
    """
    getStdin :: Process stdin stdout stderr -> stdin
    """  #388 (line in Coconut source)
    return p.processStdin  #389 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getStdin)  #385 (line in Coconut source)


_coconut_typevar_O_17 = _coconut.typing.TypeVar("_coconut_typevar_O_17", infer_variance=True)  #392 (line in Coconut source)

def getStdout(p: Process[T.Any, _coconut_typevar_O_17, T.Any]) -> _coconut_typevar_O_17:  #392 (line in Coconut source)
    """
    getStdout :: Process stdin stdout stderr -> stdout
    """  #395 (line in Coconut source)
    return p.processStdout  #396 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getStdout)  #392 (line in Coconut source)


_coconut_typevar_E_17 = _coconut.typing.TypeVar("_coconut_typevar_E_17", infer_variance=True)  #399 (line in Coconut source)

def getStderr(p: Process[T.Any, T.Any, _coconut_typevar_E_17]) -> _coconut_typevar_E_17:  #399 (line in Coconut source)
    """
    getStderr :: Process stdin stdout stderr -> stderr
    """  #402 (line in Coconut source)
    return p.processStderr  #403 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getStderr)  #399 (line in Coconut source)


@_coconut_tco  #406 (line in Coconut source)
def getPid(p: Process[T.Any, T.Any, T.Any]) -> IO[Maybe[int]]:  #406 (line in Coconut source)
    """
    getPid :: Process stdin stdout stderr -> IO (Maybe Pid)
    """  #409 (line in Coconut source)
    return _coconut_tail_call_of(_P.getPid)(p.unsafeProcessHandle)  #410 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getPid)  #406 (line in Coconut source)


_coconut_typevar_I_18 = _coconut.typing.TypeVar("_coconut_typevar_I_18", infer_variance=True)  #413 (line in Coconut source)
_coconut_typevar_O_18 = _coconut.typing.TypeVar("_coconut_typevar_O_18", infer_variance=True)  #413 (line in Coconut source)
_coconut_typevar_E_18 = _coconut.typing.TypeVar("_coconut_typevar_E_18", infer_variance=True)  #413 (line in Coconut source)

@_coconut_tco  #413 (line in Coconut source)
def startProcess(pc: _coconut.typing.Union[ProcessConfig[_coconut_typevar_I_18, _coconut_typevar_O_18, _coconut_typevar_E_18], str]) -> IO[Process[_coconut_typevar_I_18, _coconut_typevar_O_18, _coconut_typevar_E_18]]:  #413 (line in Coconut source)
    """
    startProcess :: MonadIO m => ProcessConfig stdin stdout stderr -> m (Process stdin stdout stderr)
    -- stopProcess has to be called on it at some point; withProcessWait and
    --  withProcessTerm do that by themselves
    """  #418 (line in Coconut source)
    _coconut_where_config_1 = _config(pc)  #422 (line in Coconut source)


    @_coconut_tco  #425 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #425 (line in Coconut source)
    def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #425 (line in Coconut source)
        _coconut_match_check_3 = False  #425 (line in Coconut source)
        if TYPE_CHECKING:  #425 (line in Coconut source)
            _coconut_match_set_name_h_in = _coconut_sentinel  #425 (line in Coconut source)
            _coconut_match_set_name_h_out = _coconut_sentinel  #425 (line in Coconut source)
            _coconut_match_set_name_h_err = _coconut_sentinel  #425 (line in Coconut source)
            _coconut_match_set_name_ph = _coconut_sentinel  #425 (line in Coconut source)
            h_in = _coconut_sentinel  #425 (line in Coconut source)
            h_out = _coconut_sentinel  #425 (line in Coconut source)
            h_err = _coconut_sentinel  #425 (line in Coconut source)
            ph = _coconut_sentinel  #425 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #425 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #425 (line in Coconut source)
        if _coconut_match_args_len == 1:  #425 (line in Coconut source)
            _coconut_match_temp_7 = _coconut_match_args[0]  #425 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_7) == 4):  #425 (line in Coconut source)
                _coconut_match_set_name_h_in = _coconut_match_temp_7[0]  #425 (line in Coconut source)
                _coconut_match_set_name_h_out = _coconut_match_temp_7[1]  #425 (line in Coconut source)
                _coconut_match_set_name_h_err = _coconut_match_temp_7[2]  #425 (line in Coconut source)
                _coconut_match_set_name_ph = _coconut_match_temp_7[3]  #425 (line in Coconut source)
                if not _coconut_match_kwargs:  #425 (line in Coconut source)
                    _coconut_match_check_3 = True  #425 (line in Coconut source)
        if _coconut_match_check_3:  #425 (line in Coconut source)
            h_in = _coconut_match_set_name_h_in  #425 (line in Coconut source)
            h_out = _coconut_match_set_name_h_out  #425 (line in Coconut source)
            h_err = _coconut_match_set_name_h_err  #425 (line in Coconut source)
            ph = _coconut_match_set_name_ph  #425 (line in Coconut source)
        if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)):  #425 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \')) `bind` (def ((h_in, h_out, h_err, ph)) => _set_up(config, (h_in, h_out, h_err), ph))) where:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #425 (line in Coconut source)
        if _coconut_match_check_3 is False:  #425 (line in Coconut source)
            raise _coconut_FunctionMatchError(')) `bind` (def ((h_in, h_out, h_err, ph)) => _set_up(config, (h_in, h_out, h_err), ph))) where:', _coconut_match_args, _coconut_match_kwargs)  #425 (line in Coconut source)
        return _coconut_tail_call_of(_set_up)(_coconut_where_config_1, (h_in, h_out, h_err), ph)  #425 (line in Coconut source)

    return _coconut_tail_call_of(mask_)(  #419 (line in Coconut source)
        (bind)  #421 (line in Coconut source)
        (createProcess(_coconut_where_config_1.pcProcess._replace(  #419 (line in Coconut source)
        std_in=_coconut_where_config_1.pcStdin.ssStream, std_out=_coconut_where_config_1.pcStdout.ssStream, std_err=_coconut_where_config_1.pcStderr.ssStream)), (_coconut_lambda_1)))  #420 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(startProcess)  #413 (line in Coconut source)


@_coconut_tco  #425 (line in Coconut source)
def _set_up(  #425 (line in Coconut source)
    config: ProcessConfig[T.Any, T.Any, T.Any], pipes: T.Any, ph: ProcessHandle  #426 (line in Coconut source)
    ) -> IO[Process[T.Any, T.Any, T.Any]]:  #427 (line in Coconut source)
    def _coconut_lambda_builder_1(_coconut_lambda_locals_1, _coconut_lambda_refs_1):  #428 (line in Coconut source)
        if TYPE_CHECKING:  #428 (line in Coconut source)
            code = _coconut.typing.cast(_coconut.typing.Any, None)  #428 (line in Coconut source)
        else:  #428 (line in Coconut source)
            try: code = _coconut_lambda_locals_1['code'] if 'code' in _coconut_lambda_locals_1 else _coconut_lambda_refs_1()[0]()  #428 (line in Coconut source)
            except _coconut.NameError: pass  #428 (line in Coconut source)
        if TYPE_CHECKING:  #428 (line in Coconut source)
            _coconut_lambda_2 = (lambda _coconut_lambda_arg_0: ([(Process(config, streams[0], streams[1], streams[2], ph, code, cleanup)) for [streams, cleanup] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #432 (line in Coconut source)
        else:  #428 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #428 (line in Coconut source)
            def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #428 (line in Coconut source)
                _coconut_match_check_4 = False  #428 (line in Coconut source)
                if TYPE_CHECKING:  #428 (line in Coconut source)
                    _coconut_match_set_name_streams = _coconut_sentinel  #428 (line in Coconut source)
                    _coconut_match_set_name_cleanup = _coconut_sentinel  #428 (line in Coconut source)
                    streams = _coconut_sentinel  #428 (line in Coconut source)
                    cleanup = _coconut_sentinel  #428 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #432 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #428 (line in Coconut source)
                if _coconut_match_args_len == 1:  #428 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0]  #428 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list) or _coconut.isinstance(_coconut_match_temp_8, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_8) == 2):  #428 (line in Coconut source)
                        _coconut_match_set_name_streams = _coconut_match_temp_8[0]  #428 (line in Coconut source)
                        _coconut_match_set_name_cleanup = _coconut_match_temp_8[1]  #428 (line in Coconut source)
                        if not _coconut_match_kwargs:  #428 (line in Coconut source)
                            _coconut_match_check_4 = True  #428 (line in Coconut source)
                if _coconut_match_check_4:  #428 (line in Coconut source)
                    streams = _coconut_match_set_name_streams  #428 (line in Coconut source)
                    cleanup = _coconut_match_set_name_cleanup  #428 (line in Coconut source)
                if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_8, _coconut.str_like_types)):  #428 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'|> fmap$(def ((streams, cleanup)) => Process(config, streams[0], streams[1], streams[2], ph, code, cleanup))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #428 (line in Coconut source)
                if _coconut_match_check_4 is False:  #428 (line in Coconut source)
                    raise _coconut_FunctionMatchError('|> fmap$(def ((streams, cleanup)) => Process(config, streams[0], streams[1], streams[2], ph, code, cleanup))', _coconut_match_args, _coconut_match_kwargs)  #428 (line in Coconut source)
                return Process(config, streams[0], streams[1], streams[2], ph, code, cleanup)  #432 (line in Coconut source)

        return _coconut_lambda_2  #428 (line in Coconut source)
    return _coconut_tail_call_of((bind))(newEmptyTMVarIO, (lambda code:  #428 (line in Coconut source)
        ((fmap)(((lambda _coconut_lambda_arg_0: ([(Process(config, streams[0], streams[1], streams[2], ph, code, cleanup)) for [streams, cleanup] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_1(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: code, )))),  #432 (line in Coconut source)
        (seqM)(  #431 (line in Coconut source)
        forkIO((bind)(waitForProcess(ph), (lambda result: atomically(putTMVar(code, result))))),  #430 (line in Coconut source)
        _connected(list(zip([config.pcStdin, config.pcStdout, config.pcStderr], pipes)), config, _stopped(code, ph)))))))  #431 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_set_up)  #425 (line in Coconut source)


@_coconut_tco  #436 (line in Coconut source)
def _connected(specs: T.List[T.Any], config: T.Any, stop: IO[T.Any]) -> IO[(_coconut.typing.Tuple[T.List[T.Any], IO[T.Any]])]:  #436 (line in Coconut source)
    """What each of specs gives, and what undoes them all, which happens if one fails."""  #437 (line in Coconut source)
    @_coconut_tco  #438 (line in Coconut source)
    @_coconut_match_params('2 _coconut_match_arg_0, _coconut_match_arg_1')  #438 (line in Coconut source)
    def _coconut_lambda_3(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #438 (line in Coconut source)
        _coconut_match_check_5 = False  #438 (line in Coconut source)
        if TYPE_CHECKING:  #438 (line in Coconut source)
            _coconut_match_set_name_done = _coconut_sentinel  #438 (line in Coconut source)
            _coconut_match_set_name_cleanup = _coconut_sentinel  #438 (line in Coconut source)
            _coconut_match_set_name_spec = _coconut_sentinel  #438 (line in Coconut source)
            _coconut_match_set_name_pipe = _coconut_sentinel  #438 (line in Coconut source)
            done = _coconut_sentinel  #438 (line in Coconut source)
            cleanup = _coconut_sentinel  #438 (line in Coconut source)
            spec = _coconut_sentinel  #438 (line in Coconut source)
            pipe = _coconut_sentinel  #438 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #438 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #438 (line in Coconut source)
        if _coconut_match_args_len == 2:  #438 (line in Coconut source)
            _coconut_match_temp_9 = _coconut_match_args[0]  #438 (line in Coconut source)
            _coconut_match_temp_10 = _coconut_match_args[1]  #438 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list) or _coconut.isinstance(_coconut_match_temp_9, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_9) == 2) and ((_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list) or _coconut.isinstance(_coconut_match_temp_10, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_10) == 2):  #438 (line in Coconut source)
                _coconut_match_set_name_done = _coconut_match_temp_9[0]  #438 (line in Coconut source)
                _coconut_match_set_name_cleanup = _coconut_match_temp_9[1]  #438 (line in Coconut source)
                _coconut_match_set_name_spec = _coconut_match_temp_10[0]  #438 (line in Coconut source)
                _coconut_match_set_name_pipe = _coconut_match_temp_10[1]  #438 (line in Coconut source)
                if not _coconut_match_kwargs:  #438 (line in Coconut source)
                    _coconut_match_check_5 = True  #438 (line in Coconut source)
        if _coconut_match_check_5:  #438 (line in Coconut source)
            done = _coconut_match_set_name_done  #438 (line in Coconut source)
            cleanup = _coconut_match_set_name_cleanup  #438 (line in Coconut source)
            spec = _coconut_match_set_name_spec  #438 (line in Coconut source)
            pipe = _coconut_match_set_name_pipe  #438 (line in Coconut source)
        if _coconut_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_9, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_10, _coconut.str_like_types)):  #438 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'(def ((done, cleanup), (spec, pipe)) => (\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #438 (line in Coconut source)
        if _coconut_match_check_5 is False:  #438 (line in Coconut source)
            raise _coconut_FunctionMatchError('(def ((done, cleanup), (spec, pipe)) => (', _coconut_match_args, _coconut_match_kwargs)  #438 (line in Coconut source)
        if TYPE_CHECKING:  #438 (line in Coconut source)
            _coconut_lambda_4 = (lambda _coconut_lambda_arg_0: ([(([*done, x], (finally_)(undo, cleanup))) for [x, undo] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #441 (line in Coconut source)
        else:  #438 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #438 (line in Coconut source)
            def _coconut_lambda_4(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #438 (line in Coconut source)
                _coconut_match_check_6 = False  #438 (line in Coconut source)
                if TYPE_CHECKING:  #438 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #438 (line in Coconut source)
                    _coconut_match_set_name_undo = _coconut_sentinel  #438 (line in Coconut source)
                    x = _coconut_sentinel  #438 (line in Coconut source)
                    undo = _coconut_sentinel  #438 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #441 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #438 (line in Coconut source)
                if _coconut_match_args_len == 1:  #438 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[0]  #438 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list) or _coconut.isinstance(_coconut_match_temp_11, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_11) == 2):  #438 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_11[0]  #438 (line in Coconut source)
                        _coconut_match_set_name_undo = _coconut_match_temp_11[1]  #438 (line in Coconut source)
                        if not _coconut_match_kwargs:  #438 (line in Coconut source)
                            _coconut_match_check_6 = True  #438 (line in Coconut source)
                if _coconut_match_check_6:  #438 (line in Coconut source)
                    x = _coconut_match_set_name_x  #438 (line in Coconut source)
                    undo = _coconut_match_set_name_undo  #438 (line in Coconut source)
                if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_11, _coconut.str_like_types)):  #438 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'|> fmap$(def ((x, undo)) => ([*done, x], undo `finally_` cleanup))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #438 (line in Coconut source)
                if _coconut_match_check_6 is False:  #438 (line in Coconut source)
                    raise _coconut_FunctionMatchError('|> fmap$(def ((x, undo)) => ([*done, x], undo `finally_` cleanup))', _coconut_match_args, _coconut_match_kwargs)  #438 (line in Coconut source)
                return ([*done, x], (finally_)(undo, cleanup))  #441 (line in Coconut source)

        return _coconut_tail_call_of((fmap))(((lambda _coconut_lambda_arg_0: ([(([*done, x], (finally_)(undo, cleanup))) for [x, undo] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_4),  #441 (line in Coconut source)
                ((onException)(spec.ssCreate(config, pipe), cleanup)))  #440 (line in Coconut source)

    return _coconut_tail_call_of(foldM)((_coconut_lambda_3),  #438 (line in Coconut source)
        ([], stop),  #443 (line in Coconut source)
        specs)  #444 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_connected)  #436 (line in Coconut source)


@_coconut_tco  #448 (line in Coconut source)
def _stopped(code: TMVar[ExitCode], ph: ProcessHandle) -> IO[T.Any]:  #448 (line in Coconut source)
    """Terminates a process if it's running, and waits for it."""  #449 (line in Coconut source)
    return _coconut_tail_call_of((bind))(atomically(tryReadTMVar(code)),  #450 (line in Coconut source)
        (lambda found: IO.__pure__(()) if (isinstance)(found, Just) else (seqM)(terminateProcess(ph), atomically(  #451 (line in Coconut source)
            readTMVar(code)))))  #452 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_stopped)  #448 (line in Coconut source)


@_coconut_tco  #457 (line in Coconut source)
def stopProcess(p: Process[T.Any, T.Any, T.Any]) -> IO[Unit]:  #457 (line in Coconut source)
    """
    stopProcess :: MonadIO m => Process stdin stdout stderr -> m ()
    -- closes its pipes, and terminates it if it's still running
    """  #461 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(const(()), p.processCleanup)  #462 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stopProcess)  #457 (line in Coconut source)


_coconut_typevar_I_19 = _coconut.typing.TypeVar("_coconut_typevar_I_19", infer_variance=True)  #465 (line in Coconut source)
_coconut_typevar_O_19 = _coconut.typing.TypeVar("_coconut_typevar_O_19", infer_variance=True)  #465 (line in Coconut source)
_coconut_typevar_E_19 = _coconut.typing.TypeVar("_coconut_typevar_E_19", infer_variance=True)  #465 (line in Coconut source)
_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #465 (line in Coconut source)

@_coconut_tco  #465 (line in Coconut source)
def withProcessTerm(pc: _coconut.typing.Union[ProcessConfig[_coconut_typevar_I_19, _coconut_typevar_O_19, _coconut_typevar_E_19], str], action: _coconut.typing.Callable[[Process[_coconut_typevar_I_19, _coconut_typevar_O_19, _coconut_typevar_E_19]], IO[_coconut_typevar_A_4]]) -> IO[_coconut_typevar_A_4]:  #465 (line in Coconut source)
    """
    withProcessTerm :: MonadUnliftIO m => ProcessConfig stdin stdout stderr -> (Process stdin stdout stderr -> m a) -> m a
    -- terminates the process once action is done
    """  #469 (line in Coconut source)
    return _coconut_tail_call_of(bracket)(startProcess(pc), stopProcess, action)  #470 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withProcessTerm)  #465 (line in Coconut source)


_coconut_typevar_I_20 = _coconut.typing.TypeVar("_coconut_typevar_I_20", infer_variance=True)  #473 (line in Coconut source)
_coconut_typevar_O_20 = _coconut.typing.TypeVar("_coconut_typevar_O_20", infer_variance=True)  #473 (line in Coconut source)
_coconut_typevar_E_20 = _coconut.typing.TypeVar("_coconut_typevar_E_20", infer_variance=True)  #473 (line in Coconut source)
_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #473 (line in Coconut source)

@_coconut_tco  #473 (line in Coconut source)
def withProcessWait(pc: _coconut.typing.Union[ProcessConfig[_coconut_typevar_I_20, _coconut_typevar_O_20, _coconut_typevar_E_20], str], action: _coconut.typing.Callable[[Process[_coconut_typevar_I_20, _coconut_typevar_O_20, _coconut_typevar_E_20]], IO[_coconut_typevar_A_5]]) -> IO[_coconut_typevar_A_5]:  #473 (line in Coconut source)
    """
    withProcessWait :: MonadUnliftIO m => ProcessConfig stdin stdout stderr -> (Process stdin stdout stderr -> m a) -> m a
    -- waits for the process to finish once action is done
    """  #477 (line in Coconut source)
    return _coconut_tail_call_of(withProcessTerm)(pc, lambda p: (bind)(action(p), (lambda x: (fmap)(const(x), waitExitCode(p)))))  #478 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withProcessWait)  #473 (line in Coconut source)


_coconut_typevar_I_21 = _coconut.typing.TypeVar("_coconut_typevar_I_21", infer_variance=True)  #481 (line in Coconut source)
_coconut_typevar_O_21 = _coconut.typing.TypeVar("_coconut_typevar_O_21", infer_variance=True)  #481 (line in Coconut source)
_coconut_typevar_E_21 = _coconut.typing.TypeVar("_coconut_typevar_E_21", infer_variance=True)  #481 (line in Coconut source)
_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #481 (line in Coconut source)

@_coconut_tco  #481 (line in Coconut source)
def withProcessTerm_(pc: _coconut.typing.Union[ProcessConfig[_coconut_typevar_I_21, _coconut_typevar_O_21, _coconut_typevar_E_21], str], action: _coconut.typing.Callable[[Process[_coconut_typevar_I_21, _coconut_typevar_O_21, _coconut_typevar_E_21]], IO[_coconut_typevar_A_6]]) -> IO[_coconut_typevar_A_6]:  #481 (line in Coconut source)
    """
    withProcessTerm_ :: MonadUnliftIO m => ProcessConfig stdin stdout stderr -> (Process stdin stdout stderr -> m a) -> m a
    -- (being terminated counts as failing)
    """  #485 (line in Coconut source)
    return _coconut_tail_call_of(bracket)(startProcess(pc), lambda p: (finally_)(stopProcess(p), checkExitCode(p)), action)  #486 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withProcessTerm_)  #481 (line in Coconut source)


_coconut_typevar_I_22 = _coconut.typing.TypeVar("_coconut_typevar_I_22", infer_variance=True)  #489 (line in Coconut source)
_coconut_typevar_O_22 = _coconut.typing.TypeVar("_coconut_typevar_O_22", infer_variance=True)  #489 (line in Coconut source)
_coconut_typevar_E_22 = _coconut.typing.TypeVar("_coconut_typevar_E_22", infer_variance=True)  #489 (line in Coconut source)
_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #489 (line in Coconut source)

@_coconut_tco  #489 (line in Coconut source)
def withProcessWait_(pc: _coconut.typing.Union[ProcessConfig[_coconut_typevar_I_22, _coconut_typevar_O_22, _coconut_typevar_E_22], str], action: _coconut.typing.Callable[[Process[_coconut_typevar_I_22, _coconut_typevar_O_22, _coconut_typevar_E_22]], IO[_coconut_typevar_A_7]]) -> IO[_coconut_typevar_A_7]:  #489 (line in Coconut source)
    """
    withProcessWait_ :: MonadUnliftIO m => ProcessConfig stdin stdout stderr -> (Process stdin stdout stderr -> m a) -> m a
    """  #492 (line in Coconut source)
    return _coconut_tail_call_of(withProcessTerm)(pc, lambda p: (bind)(action(p), (lambda x: (fmap)(const(x), checkExitCode(p)))))  #493 (line in Coconut source)


# Exit codes:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withProcessWait_)  #489 (line in Coconut source)


class ExitCodeException(Exception):  #499 (line in Coconut source)
    """
    data ExitCodeException = ExitCodeException {
        eceExitCode :: ExitCode, eceProcessConfig :: ProcessConfig () () (), eceStdout :: ByteString, eceStderr :: ByteString
    }
    -- a process failed
    """  #505 (line in Coconut source)

    def __init__(self, eceExitCode: ExitCode, eceProcessConfig: T.Any, eceStdout: bytes=b"", eceStderr: bytes=b""):  #507 (line in Coconut source)
        super().__init__(eceExitCode, eceProcessConfig, eceStdout, eceStderr)  #508 (line in Coconut source)
        self.eceExitCode = eceExitCode  # NOQA (an exception's fields)  #509 (line in Coconut source)
        self.eceProcessConfig = eceProcessConfig  # NOQA (an exception's fields)  #510 (line in Coconut source)
        self.eceStdout = eceStdout  # NOQA (an exception's fields)  #511 (line in Coconut source)
        self.eceStderr = eceStderr  # NOQA (an exception's fields)  #512 (line in Coconut source)


    def __str__(self) -> str:  #514 (line in Coconut source)
# (without the environment, which could have secrets in it)
        return "".join([  #516 (line in Coconut source)
            f"Received {show(self.eceExitCode)} when running\n",  #517 (line in Coconut source)
            _described(self.eceProcessConfig.pcProcess._replace(env=nothing)),  #518 (line in Coconut source)
            "Standard output:\n\n" + self.eceStdout.decode(errors="replace") if self.eceStdout else "",  #519 (line in Coconut source)
            "Standard error:\n\n" + self.eceStderr.decode(errors="replace") if self.eceStderr else ""])  #520 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #516 (line in Coconut source)

def exitCodeExceptionNoOutput(p: Process[T.Any, T.Any, T.Any], code: ExitCode) -> ExitCodeException:  #524 (line in Coconut source)
    """
    exitCodeExceptionNoOutput :: Process stdin stdout stderr -> ExitCode -> ExitCodeException
    """  #527 (line in Coconut source)
    return ExitCodeException(code, p.processConfig)  #528 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(exitCodeExceptionNoOutput)  #524 (line in Coconut source)


@_coconut_tco  #531 (line in Coconut source)
def exitCodeExceptionWithOutput(p: Process[T.Any, STM[bytes], STM[bytes]]) -> IO[ExitCodeException]:  #531 (line in Coconut source)
    """
    exitCodeExceptionWithOutput :: MonadIO m => Process stdin (STM ByteString) (STM ByteString) -> m ExitCodeException
    """  #534 (line in Coconut source)
    if TYPE_CHECKING:  #535 (line in Coconut source)
        _coconut_lambda_5 = (lambda _coconut_lambda_arg_0: ([(ExitCodeException(code, p.processConfig, out, err)) for [code, out, err] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #536 (line in Coconut source)
    else:  #535 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #535 (line in Coconut source)
        def _coconut_lambda_5(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #535 (line in Coconut source)
            _coconut_match_check_7 = False  #535 (line in Coconut source)
            if TYPE_CHECKING:  #535 (line in Coconut source)
                _coconut_match_set_name_code = _coconut_sentinel  #535 (line in Coconut source)
                _coconut_match_set_name_out = _coconut_sentinel  #535 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_sentinel  #535 (line in Coconut source)
                code = _coconut_sentinel  #535 (line in Coconut source)
                out = _coconut_sentinel  #535 (line in Coconut source)
                err = _coconut_sentinel  #535 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #535 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #535 (line in Coconut source)
            if _coconut_match_args_len == 1:  #535 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #535 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list) or _coconut.isinstance(_coconut_match_temp_12, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_12) == 3):  #535 (line in Coconut source)
                    _coconut_match_set_name_code = _coconut_match_temp_12[0]  #535 (line in Coconut source)
                    _coconut_match_set_name_out = _coconut_match_temp_12[1]  #535 (line in Coconut source)
                    _coconut_match_set_name_err = _coconut_match_temp_12[2]  #535 (line in Coconut source)
                    if not _coconut_match_kwargs:  #535 (line in Coconut source)
                        _coconut_match_check_7 = True  #535 (line in Coconut source)
            if _coconut_match_check_7:  #535 (line in Coconut source)
                code = _coconut_match_set_name_code  #535 (line in Coconut source)
                out = _coconut_match_set_name_out  #535 (line in Coconut source)
                err = _coconut_match_set_name_err  #535 (line in Coconut source)
            if _coconut_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_12, _coconut.str_like_types)):  #535 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((code, out, err)) => ExitCodeException(code, p.processConfig, out, err)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #535 (line in Coconut source)
            if _coconut_match_check_7 is False:  #535 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((code, out, err)) => ExitCodeException(code, p.processConfig, out, err)', _coconut_match_args, _coconut_match_kwargs)  #535 (line in Coconut source)
            return ExitCodeException(code, p.processConfig, out, err)  #536 (line in Coconut source)

    return _coconut_tail_call_of((fmap))(  #535 (line in Coconut source)
        ((lambda _coconut_lambda_arg_0: ([(ExitCodeException(code, p.processConfig, out, err)) for [code, out, err] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_5),  #536 (line in Coconut source)
        atomically(_all_of(waitExitCodeSTM(p), getStdout(p), getStderr(p))))  #535 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(exitCodeExceptionWithOutput)  #531 (line in Coconut source)


@_coconut_tco  #540 (line in Coconut source)
def waitExitCodeSTM(p: Process[T.Any, T.Any, T.Any]) -> STM[ExitCode]:  #540 (line in Coconut source)
    """
    waitExitCodeSTM :: Process stdin stdout stderr -> STM ExitCode
    """  #543 (line in Coconut source)
    return _coconut_tail_call_of(readTMVar)(p.processExitCode)  #544 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitExitCodeSTM)  #540 (line in Coconut source)


@_coconut_tco  #547 (line in Coconut source)
def waitExitCode(p: Process[T.Any, T.Any, T.Any]) -> IO[ExitCode]:  #547 (line in Coconut source)
    """
    waitExitCode :: MonadIO m => Process stdin stdout stderr -> m ExitCode
    """  #550 (line in Coconut source)
    return _coconut_tail_call_of(atomically)(waitExitCodeSTM(p))  #551 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitExitCode)  #547 (line in Coconut source)


@_coconut_tco  #554 (line in Coconut source)
def getExitCodeSTM(p: Process[T.Any, T.Any, T.Any]) -> STM[Maybe[ExitCode]]:  #554 (line in Coconut source)
    """
    getExitCodeSTM :: Process stdin stdout stderr -> STM (Maybe ExitCode)
    """  #557 (line in Coconut source)
    return _coconut_tail_call_of(tryReadTMVar)(p.processExitCode)  #558 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getExitCodeSTM)  #554 (line in Coconut source)


@_coconut_tco  #561 (line in Coconut source)
def getExitCode(p: Process[T.Any, T.Any, T.Any]) -> IO[Maybe[ExitCode]]:  #561 (line in Coconut source)
    """
    getExitCode :: MonadIO m => Process stdin stdout stderr -> m (Maybe ExitCode)
    -- Nothing if it's still running
    """  #565 (line in Coconut source)
    return _coconut_tail_call_of(atomically)(getExitCodeSTM(p))  #566 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getExitCode)  #561 (line in Coconut source)


@_coconut_tco  #569 (line in Coconut source)
def checkExitCodeSTM(p: Process[T.Any, T.Any, T.Any]) -> STM[Unit]:  #569 (line in Coconut source)
    """
    checkExitCodeSTM :: Process stdin stdout stderr -> STM ()
    """  #572 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(const(()), _checked(p, STM.__pure__(b""), STM.__pure__(b"")))  #573 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkExitCodeSTM)  #569 (line in Coconut source)


@_coconut_tco  #576 (line in Coconut source)
def checkExitCode(p: Process[T.Any, T.Any, T.Any]) -> IO[Unit]:  #576 (line in Coconut source)
    """
    checkExitCode :: MonadIO m => Process stdin stdout stderr -> m ()
    -- waits for the process, and throws an ExitCodeException if it failed
    """  #580 (line in Coconut source)
    return _coconut_tail_call_of(atomically)(checkExitCodeSTM(p))  #581 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkExitCode)  #576 (line in Coconut source)


@_coconut_tco  #584 (line in Coconut source)
def _checked(p: Process[T.Any, T.Any, T.Any], stdout: STM[bytes], stderr: STM[bytes]) -> STM[(_coconut.typing.Tuple[bytes, bytes])]:  #584 (line in Coconut source)
    """The output of a process, unless it fails."""  #585 (line in Coconut source)
    @_coconut_tco  #586 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #586 (line in Coconut source)
    def _coconut_lambda_6(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #586 (line in Coconut source)
        _coconut_match_check_8 = False  #586 (line in Coconut source)
        if TYPE_CHECKING:  #586 (line in Coconut source)
            _coconut_match_set_name_code = _coconut_sentinel  #586 (line in Coconut source)
            _coconut_match_set_name_out = _coconut_sentinel  #586 (line in Coconut source)
            _coconut_match_set_name_err = _coconut_sentinel  #586 (line in Coconut source)
            code = _coconut_sentinel  #586 (line in Coconut source)
            out = _coconut_sentinel  #586 (line in Coconut source)
            err = _coconut_sentinel  #586 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #586 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #586 (line in Coconut source)
        if _coconut_match_args_len == 1:  #586 (line in Coconut source)
            _coconut_match_temp_13 = _coconut_match_args[0]  #586 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list) or _coconut.isinstance(_coconut_match_temp_13, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_13) == 3):  #586 (line in Coconut source)
                _coconut_match_set_name_code = _coconut_match_temp_13[0]  #586 (line in Coconut source)
                _coconut_match_set_name_out = _coconut_match_temp_13[1]  #586 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_match_temp_13[2]  #586 (line in Coconut source)
                if not _coconut_match_kwargs:  #586 (line in Coconut source)
                    _coconut_match_check_8 = True  #586 (line in Coconut source)
        if _coconut_match_check_8:  #586 (line in Coconut source)
            code = _coconut_match_set_name_code  #586 (line in Coconut source)
            out = _coconut_match_set_name_out  #586 (line in Coconut source)
            err = _coconut_match_set_name_err  #586 (line in Coconut source)
        if _coconut_match_check_8 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_13, _coconut.str_like_types)):  #586 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'_all_of(waitExitCodeSTM(p), stdout, stderr) `bind` (def ((code, out, err)) => (\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #586 (line in Coconut source)
        if _coconut_match_check_8 is False:  #586 (line in Coconut source)
            raise _coconut_FunctionMatchError('_all_of(waitExitCodeSTM(p), stdout, stderr) `bind` (def ((code, out, err)) => (', _coconut_match_args, _coconut_match_kwargs)  #586 (line in Coconut source)
        if (isinstance)(code, ExitSuccess):  #587 (line in Coconut source)
            return _coconut_tail_call_of(STM.__pure__)((out, err))  #587 (line in Coconut source)
        return _coconut_tail_call_of(throwSTM)(ExitCodeException(code, p.processConfig, out, err))  #588 (line in Coconut source)

    return _coconut_tail_call_of((bind))(_all_of(waitExitCodeSTM(p), stdout, stderr), (_coconut_lambda_6))  #586 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_checked)  #584 (line in Coconut source)


@_coconut_tco  #592 (line in Coconut source)
def _all_of(*stms: STM[T.Any]) -> STM[T.Any]:  #592 (line in Coconut source)
    return _coconut_tail_call_of(foldM)(lambda done, stm: (fmap)(lambda x: (*done, x), stm), (), stms)  #593 (line in Coconut source)


# Running a process to the end:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_all_of)  #592 (line in Coconut source)


@_coconut_tco  #599 (line in Coconut source)
def runProcess(pc: _coconut.typing.Union[ProcessConfig[T.Any, T.Any, T.Any], str]) -> IO[ExitCode]:  #599 (line in Coconut source)
    """
    runProcess :: MonadIO m => ProcessConfig stdin stdout stderr -> m ExitCode
    """  #602 (line in Coconut source)
    return _coconut_tail_call_of(withProcessTerm)(pc, waitExitCode)  #603 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runProcess)  #599 (line in Coconut source)


@_coconut_tco  #606 (line in Coconut source)
def runProcess_(pc: _coconut.typing.Union[ProcessConfig[T.Any, T.Any, T.Any], str]) -> IO[Unit]:  #606 (line in Coconut source)
    """
    runProcess_ :: MonadIO m => ProcessConfig stdin stdout stderr -> m ()
    """  #609 (line in Coconut source)
    return _coconut_tail_call_of(withProcessTerm)(pc, checkExitCode)  #610 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runProcess_)  #606 (line in Coconut source)


@_coconut_tco  #613 (line in Coconut source)
def readProcess(pc: _coconut.typing.Union[ProcessConfig[T.Any, T.Any, T.Any], str]) -> IO[(_coconut.typing.Tuple[ExitCode, bytes, bytes])]:  #613 (line in Coconut source)
    """
    readProcess :: MonadIO m => ProcessConfig stdin stdoutIgnored stderrIgnored -> m (ExitCode, ByteString, ByteString)
    """  #616 (line in Coconut source)
    return _coconut_tail_call_of(withProcessTerm)(_reading_both(pc), lambda p: atomically(_all_of(waitExitCodeSTM(p), getStdout(p), getStderr(p))))  #617 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readProcess)  #613 (line in Coconut source)


@_coconut_tco  #620 (line in Coconut source)
def readProcess_(pc: _coconut.typing.Union[ProcessConfig[T.Any, T.Any, T.Any], str]) -> IO[(_coconut.typing.Tuple[bytes, bytes])]:  #620 (line in Coconut source)
    """
    readProcess_ :: MonadIO m => ProcessConfig stdin stdoutIgnored stderrIgnored -> m (ByteString, ByteString)
    """  #623 (line in Coconut source)
    return _coconut_tail_call_of(withProcessTerm)(_reading_both(pc), lambda p: atomically(_checked(p, getStdout(p), getStderr(p))))  #624 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readProcess_)  #620 (line in Coconut source)


@_coconut_tco  #627 (line in Coconut source)
def _reading_both(pc: T.Any) -> ProcessConfig[T.Any, STM[bytes], STM[bytes]]:  #627 (line in Coconut source)
    return _coconut_tail_call_of((setStderr))(byteStringOutput,  #628 (line in Coconut source)
        (setStdout)(byteStringOutput, pc))  #630 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_reading_both)  #627 (line in Coconut source)


@_coconut_tco  #635 (line in Coconut source)
def readProcessStdout(pc: _coconut.typing.Union[ProcessConfig[T.Any, T.Any, T.Any], str]) -> IO[(_coconut.typing.Tuple[ExitCode, bytes])]:  #635 (line in Coconut source)
    """
    readProcessStdout :: MonadIO m => ProcessConfig stdin stdoutIgnored stderr -> m (ExitCode, ByteString)
    """  #638 (line in Coconut source)
    return _coconut_tail_call_of(withProcessTerm)(setStdout(byteStringOutput, pc), lambda p: atomically(_all_of(waitExitCodeSTM(p), getStdout(p))))  #639 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readProcessStdout)  #635 (line in Coconut source)


@_coconut_tco  #642 (line in Coconut source)
def readProcessStdout_(pc: _coconut.typing.Union[ProcessConfig[T.Any, T.Any, T.Any], str]) -> IO[bytes]:  #642 (line in Coconut source)
    """
    readProcessStdout_ :: MonadIO m => ProcessConfig stdin stdoutIgnored stderr -> m ByteString
    """  #645 (line in Coconut source)
    def _coconut_lambda_builder_2(_coconut_lambda_locals_2, _coconut_lambda_refs_2):  #646 (line in Coconut source)
        if TYPE_CHECKING:  #646 (line in Coconut source)
            p = _coconut.typing.cast(_coconut.typing.Any, None)  #648 (line in Coconut source)
        else:  #646 (line in Coconut source)
            try: p = _coconut_lambda_locals_2['p'] if 'p' in _coconut_lambda_locals_2 else _coconut_lambda_refs_2()[0]()  #646 (line in Coconut source)
            except _coconut.NameError: pass  #646 (line in Coconut source)
        if TYPE_CHECKING:  #646 (line in Coconut source)
            _coconut_lambda_7 = (lambda _coconut_lambda_arg_0: ([(out) for [out, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #648 (line in Coconut source)
        else:  #646 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #646 (line in Coconut source)
            def _coconut_lambda_7(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #646 (line in Coconut source)
                _coconut_match_check_9 = False  #646 (line in Coconut source)
                if TYPE_CHECKING:  #646 (line in Coconut source)
                    _coconut_match_set_name_out = _coconut_sentinel  #646 (line in Coconut source)
                    out = _coconut_sentinel  #646 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #648 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #646 (line in Coconut source)
                if _coconut_match_args_len == 1:  #646 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[0]  #646 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list) or _coconut.isinstance(_coconut_match_temp_14, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_14) == 2):  #646 (line in Coconut source)
                        _coconut_match_set_name_out = _coconut_match_temp_14[0]  #646 (line in Coconut source)
                        if not _coconut_match_kwargs:  #646 (line in Coconut source)
                            _coconut_match_check_9 = True  #646 (line in Coconut source)
                if _coconut_match_check_9:  #646 (line in Coconut source)
                    out = _coconut_match_set_name_out  #646 (line in Coconut source)
                if _coconut_match_check_9 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_14, _coconut.str_like_types)):  #646 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'p => atomically(_checked(p, getStdout(p), STM.__pure__(b"")) |> fmap$(def ((out, _)) => out)),\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #646 (line in Coconut source)
                if _coconut_match_check_9 is False:  #646 (line in Coconut source)
                    raise _coconut_FunctionMatchError('p => atomically(_checked(p, getStdout(p), STM.__pure__(b"")) |> fmap$(def ((out, _)) => out)),', _coconut_match_args, _coconut_match_kwargs)  #646 (line in Coconut source)
                return out  #648 (line in Coconut source)

        return _coconut_lambda_7  #646 (line in Coconut source)
    return _coconut_tail_call_of(withProcessTerm)(  #646 (line in Coconut source)
        setStdout(byteStringOutput, pc),  #647 (line in Coconut source)
        lambda p: atomically((fmap)(((lambda _coconut_lambda_arg_0: ([(out) for [out, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_2(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: p, )))), _checked(p, getStdout(p), STM.__pure__(b"")))))  #648 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readProcessStdout_)  #642 (line in Coconut source)


@_coconut_tco  #652 (line in Coconut source)
def readProcessStderr(pc: _coconut.typing.Union[ProcessConfig[T.Any, T.Any, T.Any], str]) -> IO[(_coconut.typing.Tuple[ExitCode, bytes])]:  #652 (line in Coconut source)
    """
    readProcessStderr :: MonadIO m => ProcessConfig stdin stdout stderrIgnored -> m (ExitCode, ByteString)
    """  #655 (line in Coconut source)
    return _coconut_tail_call_of(withProcessTerm)(setStderr(byteStringOutput, pc), lambda p: atomically(_all_of(waitExitCodeSTM(p), getStderr(p))))  #656 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readProcessStderr)  #652 (line in Coconut source)


@_coconut_tco  #659 (line in Coconut source)
def readProcessStderr_(pc: _coconut.typing.Union[ProcessConfig[T.Any, T.Any, T.Any], str]) -> IO[bytes]:  #659 (line in Coconut source)
    """
    readProcessStderr_ :: MonadIO m => ProcessConfig stdin stdout stderrIgnored -> m ByteString
    """  #662 (line in Coconut source)
    def _coconut_lambda_builder_3(_coconut_lambda_locals_3, _coconut_lambda_refs_3):  #663 (line in Coconut source)
        if TYPE_CHECKING:  #663 (line in Coconut source)
            p = _coconut.typing.cast(_coconut.typing.Any, None)  #665 (line in Coconut source)
        else:  #663 (line in Coconut source)
            try: p = _coconut_lambda_locals_3['p'] if 'p' in _coconut_lambda_locals_3 else _coconut_lambda_refs_3()[0]()  #663 (line in Coconut source)
            except _coconut.NameError: pass  #663 (line in Coconut source)
        if TYPE_CHECKING:  #663 (line in Coconut source)
            _coconut_lambda_8 = (lambda _coconut_lambda_arg_0: ([(err) for [_coconut_wildcard, err] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #665 (line in Coconut source)
        else:  #663 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #663 (line in Coconut source)
            def _coconut_lambda_8(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #663 (line in Coconut source)
                _coconut_match_check_10 = False  #663 (line in Coconut source)
                if TYPE_CHECKING:  #663 (line in Coconut source)
                    _coconut_match_set_name_err = _coconut_sentinel  #663 (line in Coconut source)
                    err = _coconut_sentinel  #663 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #665 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #663 (line in Coconut source)
                if _coconut_match_args_len == 1:  #663 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[0]  #663 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list) or _coconut.isinstance(_coconut_match_temp_15, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_15) == 2):  #663 (line in Coconut source)
                        _coconut_match_set_name_err = _coconut_match_temp_15[1]  #663 (line in Coconut source)
                        if not _coconut_match_kwargs:  #663 (line in Coconut source)
                            _coconut_match_check_10 = True  #663 (line in Coconut source)
                if _coconut_match_check_10:  #663 (line in Coconut source)
                    err = _coconut_match_set_name_err  #663 (line in Coconut source)
                if _coconut_match_check_10 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_15, _coconut.str_like_types)):  #663 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'p => atomically(_checked(p, STM.__pure__(b""), getStderr(p)) |> fmap$(def ((_, err)) => err)),\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #663 (line in Coconut source)
                if _coconut_match_check_10 is False:  #663 (line in Coconut source)
                    raise _coconut_FunctionMatchError('p => atomically(_checked(p, STM.__pure__(b""), getStderr(p)) |> fmap$(def ((_, err)) => err)),', _coconut_match_args, _coconut_match_kwargs)  #663 (line in Coconut source)
                return err  #665 (line in Coconut source)

        return _coconut_lambda_8  #663 (line in Coconut source)
    return _coconut_tail_call_of(withProcessTerm)(  #663 (line in Coconut source)
        setStderr(byteStringOutput, pc),  #664 (line in Coconut source)
        lambda p: atomically((fmap)(((lambda _coconut_lambda_arg_0: ([(err) for [_coconut_wildcard, err] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_3(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: p, )))), _checked(p, STM.__pure__(b""), getStderr(p)))))  #665 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readProcessStderr_)  #659 (line in Coconut source)


@_coconut_tco  #669 (line in Coconut source)
def _interleaved(pc: T.Any) -> ProcessConfig[T.Any, STM[bytes], T.Any]:  #669 (line in Coconut source)
    """With its errors going wherever its output does."""  #670 (line in Coconut source)
    return _coconut_tail_call_of((setStderr))(useHandleOpen(_subprocess.STDOUT), pc)  #671 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_interleaved)  #669 (line in Coconut source)


@_coconut_tco  #674 (line in Coconut source)
def readProcessInterleaved(pc: _coconut.typing.Union[ProcessConfig[T.Any, T.Any, T.Any], str]) -> IO[(_coconut.typing.Tuple[ExitCode, bytes])]:  #674 (line in Coconut source)
    """
    readProcessInterleaved :: MonadIO m => ProcessConfig stdin stdoutIgnored stderrIgnored -> m (ExitCode, ByteString)
    -- the output and errors together, in the order they were written
    """  #678 (line in Coconut source)
    return _coconut_tail_call_of(readProcessStdout)(_interleaved(pc))  #679 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readProcessInterleaved)  #674 (line in Coconut source)


@_coconut_tco  #682 (line in Coconut source)
def readProcessInterleaved_(pc: _coconut.typing.Union[ProcessConfig[T.Any, T.Any, T.Any], str]) -> IO[bytes]:  #682 (line in Coconut source)
    """
    readProcessInterleaved_ :: MonadIO m => ProcessConfig stdin stdoutIgnored stderrIgnored -> m ByteString
    """  #685 (line in Coconut source)
    return _coconut_tail_call_of(readProcessStdout_)(_interleaved(pc))  #686 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readProcessInterleaved_)  #682 (line in Coconut source)


__all__ = [  #689 (line in Coconut source)
    "Handle",  #690 (line in Coconut source)
    "ExitCode",  #691 (line in Coconut source)
    "ExitSuccess",  #692 (line in Coconut source)
    "ExitFailure",  #693 (line in Coconut source)
    "StdStream",  #694 (line in Coconut source)
    "Inherit",  #695 (line in Coconut source)
    "UseHandle",  #696 (line in Coconut source)
    "CreatePipe",  #697 (line in Coconut source)
    "NoStream",  #698 (line in Coconut source)
    "readProcess_",  #699 (line in Coconut source)
    "StreamSpec",  #700 (line in Coconut source)
    "mkStreamSpec",  #701 (line in Coconut source)
    "mkPipeStreamSpec",  #702 (line in Coconut source)
    "inherit",  #703 (line in Coconut source)
    "nullStream",  #704 (line in Coconut source)
    "closed",  #705 (line in Coconut source)
    "byteStringInput",  #706 (line in Coconut source)
    "ByteStringOutputException",  #707 (line in Coconut source)
    "byteStringOutput",  #708 (line in Coconut source)
    "createPipe",  #709 (line in Coconut source)
    "useHandleOpen",  #710 (line in Coconut source)
    "useHandleClose",  #711 (line in Coconut source)
    "ProcessConfig",  #712 (line in Coconut source)
    "proc",  #713 (line in Coconut source)
    "shell",  #714 (line in Coconut source)
    "setStdin",  #715 (line in Coconut source)
    "setStdout",  #716 (line in Coconut source)
    "setStderr",  #717 (line in Coconut source)
    "setWorkingDir",  #718 (line in Coconut source)
    "setWorkingDirInherit",  #719 (line in Coconut source)
    "setEnv",  #720 (line in Coconut source)
    "setEnvInherit",  #721 (line in Coconut source)
    "setCloseFds",  #722 (line in Coconut source)
    "setCreateGroup",  #723 (line in Coconut source)
    "setNewSession",  #724 (line in Coconut source)
    "setChildGroup",  #725 (line in Coconut source)
    "setChildGroupInherit",  #726 (line in Coconut source)
    "setChildUser",  #727 (line in Coconut source)
    "setChildUserInherit",  #728 (line in Coconut source)
    "Process",  #729 (line in Coconut source)
    "unsafeProcessHandle",  #730 (line in Coconut source)
    "getStdin",  #731 (line in Coconut source)
    "getStdout",  #732 (line in Coconut source)
    "getStderr",  #733 (line in Coconut source)
    "getPid",  #734 (line in Coconut source)
    "startProcess",  #735 (line in Coconut source)
    "stopProcess",  #736 (line in Coconut source)
    "withProcessTerm",  #737 (line in Coconut source)
    "withProcessWait",  #738 (line in Coconut source)
    "withProcessTerm_",  #739 (line in Coconut source)
    "withProcessWait_",  #740 (line in Coconut source)
    "ExitCodeException",  #741 (line in Coconut source)
    "exitCodeExceptionNoOutput",  #742 (line in Coconut source)
    "exitCodeExceptionWithOutput",  #743 (line in Coconut source)
    "waitExitCodeSTM",  #744 (line in Coconut source)
    "waitExitCode",  #745 (line in Coconut source)
    "getExitCodeSTM",  #746 (line in Coconut source)
    "getExitCode",  #747 (line in Coconut source)
    "checkExitCodeSTM",  #748 (line in Coconut source)
    "checkExitCode",  #749 (line in Coconut source)
    "runProcess",  #750 (line in Coconut source)
    "runProcess_",  #751 (line in Coconut source)
    "readProcess",  #752 (line in Coconut source)
    "readProcessStdout",  #753 (line in Coconut source)
    "readProcessStdout_",  #754 (line in Coconut source)
    "readProcessStderr",  #755 (line in Coconut source)
    "readProcessStderr_",  #756 (line in Coconut source)
    "readProcessInterleaved",  #757 (line in Coconut source)
    "readProcessInterleaved_"]  #758 (line in Coconut source)
