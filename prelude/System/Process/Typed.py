#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xbf15e32b

# Compiled with Coconut version 3.4.0-post_dev75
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
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, filter, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType]
else:
    from __coconut__ import *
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



if TYPE_CHECKING:  #29 (line in Coconut source)
    import typing as T  #29 (line in Coconut source)
else:  #29 (line in Coconut source)
    try:  #29 (line in Coconut source)
        T = _coconut.typing  #29 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #29 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #29 (line in Coconut source)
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
from prelude.Control.Exception import bracket  #44 (line in Coconut source)
from prelude.Control.Exception import finally_  #44 (line in Coconut source)
from prelude.Control.Exception import mask_  #44 (line in Coconut source)
from prelude.Control.Exception import onException  #44 (line in Coconut source)
from prelude.Control.Monad import foldM  #45 (line in Coconut source)
from prelude.Control.Monad.STM import STM  #46 (line in Coconut source)
from prelude.Control.Monad.STM import atomically  #46 (line in Coconut source)
from prelude.Control.Monad.STM import throwSTM  #46 (line in Coconut source)
from prelude.System.Exit import ExitCode  #47 (line in Coconut source)
from prelude.System.Exit import ExitFailure  #47 (line in Coconut source)
from prelude.System.Exit import ExitSuccess  #47 (line in Coconut source)
from prelude.System.Process import CreatePipe  #48 (line in Coconut source)
from prelude.System.Process import CreateProcess  #48 (line in Coconut source)
from prelude.System.Process import Inherit  #48 (line in Coconut source)
from prelude.System.Process import NoStream  #48 (line in Coconut source)
from prelude.System.Process import ProcessHandle  #48 (line in Coconut source)
from prelude.System.Process import ShellCommand  #48 (line in Coconut source)
from prelude.System.Process import StdStream  #48 (line in Coconut source)
from prelude.System.Process import UseHandle  #48 (line in Coconut source)
from prelude.System.Process import createProcess  #48 (line in Coconut source)
from prelude.System.Process import terminateProcess  #48 (line in Coconut source)
from prelude.System.Process import waitForProcess  #48 (line in Coconut source)
import prelude.System.Process as _P  #61 (line in Coconut source)


if TYPE_CHECKING:  #64 (line in Coconut source)
    Handle = _coconut.TypeAliasType("Handle", 'T.Any')  # type: _coconut.typing.TypeAlias  #64 (line in Coconut source)
else:  #64 (line in Coconut source)
    Handle = _coconut_type_alias('Handle', 'T.Any', _coconut.globals())  #64 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #66 (line in Coconut source)
if TYPE_CHECKING:  #66 (line in Coconut source)
    _Created = _coconut.TypeAliasType("_Created", 'IO[(_coconut.typing.Tuple[_coconut_typevar_A_0, IO[T.Any]])]', type_params=(_coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  #66 (line in Coconut source)
else:  #66 (line in Coconut source)
    _Created = _coconut_type_alias('_Created', 'IO[(_coconut.typing.Tuple[_coconut_typevar_A_0, IO[T.Any]])]', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #66 (line in Coconut source)



_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #69 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #80 (line in Coconut source)
if TYPE_CHECKING:  #69 (line in Coconut source)
    class _coconut_data_fields_StreamSpec(_coconut.typing.Tuple['StdStream', '_coconut.typing.Callable[[T.Any, Maybe[Handle]], _Created[_coconut_typevar_A_1]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #69 (line in Coconut source)
        __match_args__ = ('ssStream', 'ssCreate')  #69 (line in Coconut source)
        def __new__(cls,  #69 (line in Coconut source)
            ssStream: 'StdStream',  #70 (line in Coconut source)
            ssCreate: '_coconut.typing.Callable[[T.Any, Maybe[Handle]], _Created[_coconut_typevar_A_1]]'):  #71 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #69 (line in Coconut source)
        @_coconut.property  #69 (line in Coconut source)
        def ssStream(self) -> 'StdStream':  #69 (line in Coconut source)
            raise _coconut.NotImplementedError()  #69 (line in Coconut source)
        @_coconut.property  #69 (line in Coconut source)
        def ssCreate(self) -> '_coconut.typing.Callable[[T.Any, Maybe[Handle]], _Created[_coconut_typevar_A_1]]':  #69 (line in Coconut source)
            raise _coconut.NotImplementedError()  #69 (line in Coconut source)
else:  #69 (line in Coconut source)
    class _coconut_data_fields_StreamSpec(_coconut.NamedTuple("StreamSpec", [("ssStream", 'StdStream'), ("ssCreate", '_coconut.typing.Callable[[T.Any, Maybe[Handle]], _Created[_coconut_typevar_A_1]]')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #69 (line in Coconut source)
        __slots__ = ()  #69 (line in Coconut source)
class StreamSpec(_coconut_data_fields_StreamSpec[_coconut_typevar_A_1], _coconut.typing.Generic[_coconut_typevar_A_1]):  #69 (line in Coconut source)
    """
    data StreamSpec (streamType :: StreamType) a
    -- how to connect one of a process's streams, and what that gives:
    --  ssCreate gets the config and any pipe, and returns that and what to do
    --  when the process is done with
    """  #78 (line in Coconut source)

    __slots__ = ()  #69 (line in Coconut source)
    _coconut_is_data = True  #69 (line in Coconut source)
    __match_args__ = ('ssStream', 'ssCreate')  #69 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #69 (line in Coconut source)
    def __eq__(self, other):  #69 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #69 (line in Coconut source)
    def __hash__(self):  #69 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #69 (line in Coconut source)
    if not TYPE_CHECKING:  #69 (line in Coconut source)
        ssStream: StdStream  #69 (line in Coconut source)
        ssCreate: _coconut.typing.Callable[[T.Any, Maybe[Handle]], _Created[_coconut_typevar_A_1]]  #69 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #69 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #69 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #69 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #69 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ssStream, ssCreate,) = _coconut.data_field_getters(2)  #69 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #69 (line in Coconut source)

    def __fmap__(self,  #80 (line in Coconut source)
            func: _coconut.typing.Callable[[_coconut_typevar_A_1], _coconut_typevar_B_0]) -> StreamSpec[_coconut_typevar_B_0]:  #83 (line in Coconut source)
        def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #80 (line in Coconut source)
            if TYPE_CHECKING:  #80 (line in Coconut source)
                h = pc = _coconut.typing.cast(_coconut.typing.Any, None)  #82 (line in Coconut source)
            else:  #80 (line in Coconut source)
                try: h = _coconut_lambda_locals_0['h'] if 'h' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #80 (line in Coconut source)
                except _coconut.NameError: pass  #80 (line in Coconut source)
                try: pc = _coconut_lambda_locals_0['pc'] if 'pc' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[1]()  #80 (line in Coconut source)
                except _coconut.NameError: pass  #80 (line in Coconut source)
            if TYPE_CHECKING:  #80 (line in Coconut source)
                _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([((func(x), cleanup)) for [x, cleanup] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #83 (line in Coconut source)
            else:  #80 (line in Coconut source)
                @_coconut_match_params('1 _coconut_match_arg_0')  #80 (line in Coconut source)
                def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #80 (line in Coconut source)
                    if TYPE_CHECKING:  #80 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_sentinel  #80 (line in Coconut source)
                        _coconut_match_set_name_cleanup = _coconut_sentinel  #80 (line in Coconut source)
                        x = _coconut_sentinel  #80 (line in Coconut source)
                        cleanup = _coconut_sentinel  #80 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #80 (line in Coconut source)
                    if _coconut_match_first_arg is not _coconut_sentinel:  #80 (line in Coconut source)
                        _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #80 (line in Coconut source)
                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #80 (line in Coconut source)
                    if not (_coconut_match_args_len == 1):  #80 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((x, cleanup))', _coconut_match_args, _coconut_match_kwargs)  #80 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #80 (line in Coconut source)
                    if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #80 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((x, cleanup))', _coconut_match_args, _coconut_match_kwargs)  #80 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_0[0]  #80 (line in Coconut source)
                    _coconut_match_set_name_cleanup = _coconut_match_temp_0[1]  #80 (line in Coconut source)
                    if _coconut_match_kwargs:  #80 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((x, cleanup))', _coconut_match_args, _coconut_match_kwargs)  #80 (line in Coconut source)
                    x = _coconut_match_set_name_x  #80 (line in Coconut source)
                    cleanup = _coconut_match_set_name_cleanup  #80 (line in Coconut source)
                    if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #80 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, cleanup))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #80 (line in Coconut source)
                    return (func(x), cleanup)  #83 (line in Coconut source)

            return _coconut_lambda_0  #80 (line in Coconut source)
        return StreamSpec(  #80 (line in Coconut source)
            self.ssStream,  #81 (line in Coconut source)
            lambda pc, h: self.ssCreate(pc, h).__fmap__(  #82 (line in Coconut source)
                ((lambda _coconut_lambda_arg_0: ([((func(x), cleanup)) for [x, cleanup] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or  #83 (line in Coconut source)
            (lambda: (lambda: h, lambda: pc, ))))))  #82 (line in Coconut source)


    def __repr__(self) -> str:  #87 (line in Coconut source)
        return f"<StreamSpec {self.ssStream}>"  #87 (line in Coconut source)


    # Streams:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ssStream', 'ssCreate'))  #87 (line in Coconut source)

_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #93 (line in Coconut source)

def mkStreamSpec(  #93 (line in Coconut source)
    stream: StdStream,  #94 (line in Coconut source)
    create: _coconut.typing.Callable[[T.Any, Maybe[Handle]], _Created[_coconut_typevar_A_2]]  #95 (line in Coconut source)
    ) -> StreamSpec[_coconut_typevar_A_2]:  #96 (line in Coconut source)
    """
    mkStreamSpec :: StdStream -> (ProcessConfig () () () -> Maybe Handle -> IO (a, IO ())) -> StreamSpec streamType a
    """  #99 (line in Coconut source)
    return StreamSpec(stream, create)  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkStreamSpec)  #93 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #103 (line in Coconut source)

def mkPipeStreamSpec(create: _coconut.typing.Callable[[T.Any, Handle], _Created[_coconut_typevar_A_3]]) -> StreamSpec[_coconut_typevar_A_3]:  #103 (line in Coconut source)
    """
    mkPipeStreamSpec :: (ProcessConfig () () () -> Handle -> IO (a, IO ())) -> StreamSpec streamType a
    """  #106 (line in Coconut source)
    return StreamSpec(CreatePipe(), lambda pc, h: create(pc, h.x))  # type: ignore  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkPipeStreamSpec)  #103 (line in Coconut source)


def _plain(stream: StdStream, cleanup: IO[T.Any]=pure(())) -> StreamSpec[Unit]:  # type: ignore  #110 (line in Coconut source)
    return StreamSpec(stream, lambda _, _h: IO.__pure__(((), cleanup)))  #111 (line in Coconut source)


#: inherit :: StreamSpec anyStreamType ()
#: -- the stream of this process (the default)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_plain)  # type: ignore  #110 (line in Coconut source)


inherit: StreamSpec[Unit] = _plain(Inherit())  #116 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #116 (line in Coconut source)

#: nullStream :: StreamSpec anyStreamType ()
#: -- nothing to read, or thrown away
nullStream: StreamSpec[Unit] = _plain(NoStream())  #120 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #120 (line in Coconut source)

#: closed :: StreamSpec anyStreamType ()
#: -- (the same as nullStream here, since Python can't start a process without
#: --  the stream)
closed: StreamSpec[Unit] = nullStream  #125 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #125 (line in Coconut source)


@_coconut_tco  #128 (line in Coconut source)
def byteStringInput(bs: bytes) -> StreamSpec[Unit]:  #128 (line in Coconut source)
    """
    byteStringInput :: ByteString -> StreamSpec 'STInput ()
    -- writes bs to the process's input, in another thread
    """  #132 (line in Coconut source)
    return _coconut_tail_call_of(mkPipeStreamSpec)(  #133 (line in Coconut source)
        lambda _, h: (seqM)(forkIO(IO(lambda: _write_all(h, bs))), IO.__pure__(  #134 (line in Coconut source)
            ((), IO.__pure__(())))))  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(byteStringInput)  #128 (line in Coconut source)


def _write_all(h: Handle, bs: bytes) -> None:  #140 (line in Coconut source)
    # (a process doesn't have to read all of its input)
    try:  #142 (line in Coconut source)
        h.buffer.write(bs)  #143 (line in Coconut source)
    except BrokenPipeError:  #144 (line in Coconut source)
        pass  #145 (line in Coconut source)
    finally:  #146 (line in Coconut source)
        _close(h)  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_write_all)  #140 (line in Coconut source)


def _close(h: Handle) -> Unit:  #150 (line in Coconut source)
    try:  #151 (line in Coconut source)
        h.close()  #152 (line in Coconut source)
    except BrokenPipeError:  #153 (line in Coconut source)
        pass  #154 (line in Coconut source)
    return ()  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_close)  #150 (line in Coconut source)


class ByteStringOutputException(Exception):  #158 (line in Coconut source)
    """
    data ByteStringOutputException = ByteStringOutputException SomeException (ProcessConfig () () ())
    -- reading a process's output failed
    """  #162 (line in Coconut source)


@_coconut_tco  #165 (line in Coconut source)
def _read_output(pc: T.Any, h: Handle) -> _Created[STM[bytes]]:  #165 (line in Coconut source)
    return _coconut_tail_call_of((bind))(newEmptyTMVarIO, (lambda var:  #166 (line in Coconut source)
        ((seqM)(  #171 (line in Coconut source)
        forkIO(  #167 (line in Coconut source)
            (bind)(  #169 (line in Coconut source)
            IO(lambda: _read_all(pc, h)),  #168 (line in Coconut source)
            (lambda result: atomically(putTMVar(var, result))))),  #169 (line in Coconut source)
        IO.__pure__(  #171 (line in Coconut source)
            ((bind)(readTMVar(var), _coconut_partial(either, throwSTM, STM.__pure__)), IO.__pure__(())))))))  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_output)  #165 (line in Coconut source)


@_coconut_tco  #177 (line in Coconut source)
def _read_all(pc: T.Any, h: Handle) -> Either[Exception, bytes]:  #177 (line in Coconut source)
    try:  #178 (line in Coconut source)
        with h:  #179 (line in Coconut source)
            return Right(h.buffer.read())  #180 (line in Coconut source)
    except Exception as exc:  #181 (line in Coconut source)
        return _coconut_tail_call_of(Left)(ByteStringOutputException(exc, pc))  #182 (line in Coconut source)


#: byteStringOutput :: StreamSpec 'STOutput (STM ByteString)
#: -- reads all of the output, in another thread, for a transaction that waits
#: --  for the end of it
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_all)  #177 (line in Coconut source)


byteStringOutput: StreamSpec[STM[bytes]] = mkPipeStreamSpec(_read_output)  #188 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #188 (line in Coconut source)

#: createPipe :: StreamSpec anyStreamType Handle
#: -- a Handle to write the input to or read the output from
createPipe: StreamSpec[Handle] = mkPipeStreamSpec(  #192 (line in Coconut source)
    lambda _, h: IO.__pure__((h, IO(lambda: _close(h)))))  #193 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #192 (line in Coconut source)


@_coconut_tco  #197 (line in Coconut source)
def useHandleOpen(h: Handle) -> StreamSpec[Unit]:  #197 (line in Coconut source)
    """
    useHandleOpen :: Handle -> StreamSpec anyStreamType ()
    """  #200 (line in Coconut source)
    return _coconut_tail_call_of(_plain)(UseHandle(h))  #201 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(useHandleOpen)  #197 (line in Coconut source)


@_coconut_tco  #204 (line in Coconut source)
def useHandleClose(h: Handle) -> StreamSpec[Unit]:  #204 (line in Coconut source)
    """
    useHandleClose :: Handle -> StreamSpec anyStreamType ()
    -- closes h when the process is done with
    """  #208 (line in Coconut source)
    return _coconut_tail_call_of(_plain)(UseHandle(h), IO(lambda: _close(h)))  #209 (line in Coconut source)


# Configuration:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(useHandleClose)  #204 (line in Coconut source)


_coconut_typevar_I_0 = _coconut.typing.TypeVar("_coconut_typevar_I_0", infer_variance=True)  #215 (line in Coconut source)
_coconut_typevar_O_0 = _coconut.typing.TypeVar("_coconut_typevar_O_0", infer_variance=True)  #215 (line in Coconut source)
_coconut_typevar_E_0 = _coconut.typing.TypeVar("_coconut_typevar_E_0", infer_variance=True)  #215 (line in Coconut source)
if TYPE_CHECKING:  #215 (line in Coconut source)
    class _coconut_data_fields_ProcessConfig(_coconut.typing.Tuple['CreateProcess', 'StreamSpec[_coconut_typevar_I_0]', 'StreamSpec[_coconut_typevar_O_0]', 'StreamSpec[_coconut_typevar_E_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_E_0]):  #215 (line in Coconut source)
        __match_args__ = ('pcProcess', 'pcStdin', 'pcStdout', 'pcStderr')  #215 (line in Coconut source)
        def __new__(cls,  #215 (line in Coconut source)
            pcProcess: 'CreateProcess',  #216 (line in Coconut source)
            pcStdin: 'StreamSpec[_coconut_typevar_I_0]',  #217 (line in Coconut source)
            pcStdout: 'StreamSpec[_coconut_typevar_O_0]',  #218 (line in Coconut source)
            pcStderr: 'StreamSpec[_coconut_typevar_E_0]'):  #219 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #215 (line in Coconut source)
        @_coconut.property  #215 (line in Coconut source)
        def pcProcess(self) -> 'CreateProcess':  #215 (line in Coconut source)
            raise _coconut.NotImplementedError()  #215 (line in Coconut source)
        @_coconut.property  #215 (line in Coconut source)
        def pcStdin(self) -> 'StreamSpec[_coconut_typevar_I_0]':  #215 (line in Coconut source)
            raise _coconut.NotImplementedError()  #215 (line in Coconut source)
        @_coconut.property  #215 (line in Coconut source)
        def pcStdout(self) -> 'StreamSpec[_coconut_typevar_O_0]':  #215 (line in Coconut source)
            raise _coconut.NotImplementedError()  #215 (line in Coconut source)
        @_coconut.property  #215 (line in Coconut source)
        def pcStderr(self) -> 'StreamSpec[_coconut_typevar_E_0]':  #215 (line in Coconut source)
            raise _coconut.NotImplementedError()  #215 (line in Coconut source)
else:  #215 (line in Coconut source)
    class _coconut_data_fields_ProcessConfig(_coconut.NamedTuple("ProcessConfig", [("pcProcess", 'CreateProcess'), ("pcStdin", 'StreamSpec[_coconut_typevar_I_0]'), ("pcStdout", 'StreamSpec[_coconut_typevar_O_0]'), ("pcStderr", 'StreamSpec[_coconut_typevar_E_0]')]), _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_E_0]):  #215 (line in Coconut source)
        __slots__ = ()  #215 (line in Coconut source)
class ProcessConfig(_coconut_data_fields_ProcessConfig[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_E_0], _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_E_0]):  #215 (line in Coconut source)
    """
    data ProcessConfig stdin stdout stderr
    -- what to run and how, where the parameters are what getStdin, getStdout,
    --  and getStderr give
    """  #225 (line in Coconut source)
    __slots__ = ()  #215 (line in Coconut source)
    _coconut_is_data = True  #215 (line in Coconut source)
    __match_args__ = ('pcProcess', 'pcStdin', 'pcStdout', 'pcStderr')  #215 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #215 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #215 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #215 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #215 (line in Coconut source)
    def __eq__(self, other):  #215 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #215 (line in Coconut source)
    def __hash__(self):  #215 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #215 (line in Coconut source)
    if not TYPE_CHECKING:  #215 (line in Coconut source)
        pcProcess: CreateProcess  #215 (line in Coconut source)
        pcStdin: StreamSpec[_coconut_typevar_I_0]  #215 (line in Coconut source)
        pcStdout: StreamSpec[_coconut_typevar_O_0]  #215 (line in Coconut source)
        pcStderr: StreamSpec[_coconut_typevar_E_0]  #215 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #215 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #215 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #215 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #215 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (pcProcess, pcStdin, pcStdout, pcStderr,) = _coconut.data_field_getters(4)  #215 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #215 (line in Coconut source)

    @_coconut_tco  #226 (line in Coconut source)
    def __repr__(self) -> str:  #226 (line in Coconut source)
        return _coconut_tail_call_of(_described)(self.pcProcess)  #226 (line in Coconut source)


    def __show__(self) -> str:  #228 (line in Coconut source)
        return repr(self)  #228 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('pcProcess', 'pcStdin', 'pcStdout', 'pcStderr'))  #228 (line in Coconut source)

def _described(cp: CreateProcess) -> str:  #231 (line in Coconut source)
    _coconut_where_command_0 = (  #233 (line in Coconut source)
        f"Shell command: {cp.cmdspec.command}"  #234 (line in Coconut source)
        if (isinstance)(cp.cmdspec, ShellCommand)  #235 (line in Coconut source)
        else "Raw command: " + " ".join(  #236 (line in Coconut source)
            map(_escaped, [cp.cmdspec.executable, *cp.cmdspec.args])))  #237 (line in Coconut source)
    _coconut_where_where__0 = [f"Run from: {cp.cwd.x}",] if (isinstance)(cp.cwd, Just) else []  #240 (line in Coconut source)
    _coconut_where_env_0 = (  #241 (line in Coconut source)
        ["Modified environment:", *(f"{k}={v}" for k, v in dict(cp.env.x).items())]  #242 (line in Coconut source)
        if (isinstance)(cp.env, Just)  #243 (line in Coconut source)
        else [])  #244 (line in Coconut source)


    return "\n".join([_coconut_where_command_0, *_coconut_where_where__0, *_coconut_where_env_0, ""])  #232 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_described)  #231 (line in Coconut source)


def _escaped(arg: str) -> str:  #248 (line in Coconut source)
    return (arg  #249 (line in Coconut source)
        if arg and not set(arg) & set(" \\\"'")  #250 (line in Coconut source)
        else '"' + arg.replace("\\", "\\\\").replace('"', '\\"') + '"')  #251 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_escaped)  #248 (line in Coconut source)


def proc(executable: str, args: _coconut.typing.Iterable[str]) -> ProcessConfig[Unit, Unit, Unit]:  #255 (line in Coconut source)
    """
    proc :: FilePath -> [String] -> ProcessConfig () () ()
    """  #258 (line in Coconut source)
    return ProcessConfig(_P.proc(executable, args), inherit, inherit, inherit)  #259 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(proc)  #255 (line in Coconut source)


def shell(command: str) -> ProcessConfig[Unit, Unit, Unit]:  #262 (line in Coconut source)
    """
    shell :: String -> ProcessConfig () () ()
    """  #265 (line in Coconut source)
    return ProcessConfig(_P.shell(command), inherit, inherit, inherit)  #266 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shell)  #262 (line in Coconut source)


if TYPE_CHECKING:  #269 (line in Coconut source)
    @_coconut_tco  #269 (line in Coconut source)
    def _config(pc: T.Any) -> ProcessConfig[T.Any, T.Any, T.Any]:  #269 (line in Coconut source)
        """The config that a str is, as in Haskell's IsString instance."""  #269 (line in Coconut source)

        _coconut_case_item_0 = pc  #272 (line in Coconut source)
        if _coconut.bool():  #272 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, str)  #272 (line in Coconut source)
            _coconut_case_pc_0 = _coconut_case_item_0  #272 (line in Coconut source)
            if " " in _coconut_case_pc_0:  #272 (line in Coconut source)
                return shell(_coconut_case_pc_0)  #272 (line in Coconut source)
        if _coconut.isinstance(pc, str):  #273 (line in Coconut source)
            _coconut_case_pc_1 = _coconut_sentinel  #273 (line in Coconut source)
            return proc(_coconut_case_pc_1, [])  #273 (line in Coconut source)
        return pc  #274 (line in Coconut source)


else:  #269 (line in Coconut source)
    @_coconut_tco  #269 (line in Coconut source)
    @_coconut_match_params('0 pc', {"pc": 'T.Any', "return": 'ProcessConfig[T.Any, T.Any, T.Any]'})  #269 (line in Coconut source)
    def _config(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #269 (line in Coconut source)
        """The config that a str is, as in Haskell's IsString instance."""  #269 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #269 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #269 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #269 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #269 (line in Coconut source)
        if not _coconut_match_check_0:  #272 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #272 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("pc" in _coconut_match_kwargs)):  #272 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("pc")  #272 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_1, str):  #272 (line in Coconut source)
                    _coconut_match_set_name_pc = _coconut_match_temp_1  #272 (line in Coconut source)
                    if not _coconut_match_kwargs:  #272 (line in Coconut source)
                        _coconut_match_check_0 = True  #272 (line in Coconut source)
            if _coconut_match_check_0:  #272 (line in Coconut source)
                pc = _coconut_match_set_name_pc  #272 (line in Coconut source)
                if " " in pc:  #272 (line in Coconut source)

                    return _coconut_tail_call_of(shell)(pc)  #272 (line in Coconut source)
                else:  #272 (line in Coconut source)
                    _coconut_match_check_0 = False  #272 (line in Coconut source)

        if not _coconut_match_check_0:  #273 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #273 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("pc" in _coconut_match_kwargs)):  #273 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("pc")  #273 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_2, str):  #273 (line in Coconut source)
                    _coconut_match_set_name_pc = _coconut_match_temp_2  #273 (line in Coconut source)
                    if not _coconut_match_kwargs:  #273 (line in Coconut source)
                        _coconut_match_check_0 = True  #273 (line in Coconut source)
            if _coconut_match_check_0:  #273 (line in Coconut source)
                pc = _coconut_match_set_name_pc  #273 (line in Coconut source)

                return _coconut_tail_call_of(proc)(pc, [])  #273 (line in Coconut source)

        if not _coconut_match_check_0:  #274 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #274 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("pc" in _coconut_match_kwargs)):  #274 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("pc")  #274 (line in Coconut source)
                _coconut_match_set_name_pc = _coconut_match_temp_3  #274 (line in Coconut source)
                if not _coconut_match_kwargs:  #274 (line in Coconut source)
                    _coconut_match_check_0 = True  #274 (line in Coconut source)
            if _coconut_match_check_0:  #274 (line in Coconut source)
                pc = _coconut_match_set_name_pc  #274 (line in Coconut source)

                return pc  #274 (line in Coconut source)



        if _coconut_match_check_0 is False:  #269 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _config', _coconut_match_args, _coconut_match_kwargs)  #269 (line in Coconut source)




if TYPE_CHECKING:  #277 (line in Coconut source)
    @_coconut_tco  #277 (line in Coconut source)
    def _input_spec(spec: T.Any) -> StreamSpec[T.Any]:  #277 (line in Coconut source)

        if _coconut.isinstance(spec, str):  #279 (line in Coconut source)
            _coconut_case_spec_0 = spec  #279 (line in Coconut source)
            return byteStringInput(_coconut_case_spec_0.encode())  #279 (line in Coconut source)
        if _coconut.isinstance(spec, bytes):  #280 (line in Coconut source)
            _coconut_case_spec_1 = spec  #280 (line in Coconut source)
            return byteStringInput(_coconut_case_spec_1)  #280 (line in Coconut source)
        return spec  #281 (line in Coconut source)


else:  #277 (line in Coconut source)
    @_coconut_tco  #277 (line in Coconut source)
    @_coconut_match_params('0 spec', {"spec": 'T.Any', "return": 'StreamSpec[T.Any]'})  #277 (line in Coconut source)
    def _input_spec(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #277 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #277 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #277 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #277 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #277 (line in Coconut source)
        if not _coconut_match_check_1:  #279 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #279 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("spec" in _coconut_match_kwargs)):  #279 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("spec")  #279 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_4, str):  #279 (line in Coconut source)
                    _coconut_match_set_name_spec = _coconut_match_temp_4  #279 (line in Coconut source)
                    if not _coconut_match_kwargs:  #279 (line in Coconut source)
                        _coconut_match_check_1 = True  #279 (line in Coconut source)
            if _coconut_match_check_1:  #279 (line in Coconut source)
                spec = _coconut_match_set_name_spec  #279 (line in Coconut source)

                return _coconut_tail_call_of(byteStringInput)(spec.encode())  #279 (line in Coconut source)

        if not _coconut_match_check_1:  #280 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #280 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("spec" in _coconut_match_kwargs)):  #280 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("spec")  #280 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_5, bytes):  #280 (line in Coconut source)
                    _coconut_match_set_name_spec = _coconut_match_temp_5  #280 (line in Coconut source)
                    if not _coconut_match_kwargs:  #280 (line in Coconut source)
                        _coconut_match_check_1 = True  #280 (line in Coconut source)
            if _coconut_match_check_1:  #280 (line in Coconut source)
                spec = _coconut_match_set_name_spec  #280 (line in Coconut source)

                return _coconut_tail_call_of(byteStringInput)(spec)  #280 (line in Coconut source)

        if not _coconut_match_check_1:  #281 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #281 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("spec" in _coconut_match_kwargs)):  #281 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("spec")  #281 (line in Coconut source)
                _coconut_match_set_name_spec = _coconut_match_temp_6  #281 (line in Coconut source)
                if not _coconut_match_kwargs:  #281 (line in Coconut source)
                    _coconut_match_check_1 = True  #281 (line in Coconut source)
            if _coconut_match_check_1:  #281 (line in Coconut source)
                spec = _coconut_match_set_name_spec  #281 (line in Coconut source)

                return spec  #281 (line in Coconut source)



        if _coconut_match_check_1 is False:  #277 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _input_spec', _coconut_match_args, _coconut_match_kwargs)  #277 (line in Coconut source)




_coconut_typevar_I_1 = _coconut.typing.TypeVar("_coconut_typevar_I_1", infer_variance=True)  #284 (line in Coconut source)
_coconut_typevar_O_1 = _coconut.typing.TypeVar("_coconut_typevar_O_1", infer_variance=True)  #284 (line in Coconut source)
_coconut_typevar_E_1 = _coconut.typing.TypeVar("_coconut_typevar_E_1", infer_variance=True)  #284 (line in Coconut source)

@_coconut_tco  #291 (line in Coconut source)
def setStdin(  #284 (line in Coconut source)
    spec: _coconut.typing.Union[StreamSpec[_coconut_typevar_I_1], str, bytes],  #285 (line in Coconut source)
    pc: _coconut.typing.Union[ProcessConfig[T.Any, _coconut_typevar_O_1, _coconut_typevar_E_1], str]  #286 (line in Coconut source)
    ) -> ProcessConfig[_coconut_typevar_I_1, _coconut_typevar_O_1, _coconut_typevar_E_1]:  #287 (line in Coconut source)
    """
    setStdin :: StreamSpec 'STInput stdin -> ProcessConfig stdin0 stdout stderr -> ProcessConfig stdin stdout stderr
    -- (text or bytes are a byteStringInput)
    """  #291 (line in Coconut source)
    return _coconut_tail_call_of(_config(pc)._replace)(pcStdin=_input_spec(spec))  #292 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setStdin)  #284 (line in Coconut source)


_coconut_typevar_I_2 = _coconut.typing.TypeVar("_coconut_typevar_I_2", infer_variance=True)  #295 (line in Coconut source)
_coconut_typevar_O_2 = _coconut.typing.TypeVar("_coconut_typevar_O_2", infer_variance=True)  #295 (line in Coconut source)
_coconut_typevar_E_2 = _coconut.typing.TypeVar("_coconut_typevar_E_2", infer_variance=True)  #295 (line in Coconut source)

@_coconut_tco  #301 (line in Coconut source)
def setStdout(  #295 (line in Coconut source)
    spec: StreamSpec[_coconut_typevar_O_2],  #296 (line in Coconut source)
    pc: _coconut.typing.Union[ProcessConfig[_coconut_typevar_I_2, T.Any, _coconut_typevar_E_2], str]  #297 (line in Coconut source)
    ) -> ProcessConfig[_coconut_typevar_I_2, _coconut_typevar_O_2, _coconut_typevar_E_2]:  #298 (line in Coconut source)
    """
    setStdout :: StreamSpec 'STOutput stdout -> ProcessConfig stdin stdout0 stderr -> ProcessConfig stdin stdout stderr
    """  #301 (line in Coconut source)
    return _coconut_tail_call_of(_config(pc)._replace)(pcStdout=spec)  #302 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setStdout)  #295 (line in Coconut source)


_coconut_typevar_I_3 = _coconut.typing.TypeVar("_coconut_typevar_I_3", infer_variance=True)  #305 (line in Coconut source)
_coconut_typevar_O_3 = _coconut.typing.TypeVar("_coconut_typevar_O_3", infer_variance=True)  #305 (line in Coconut source)
_coconut_typevar_E_3 = _coconut.typing.TypeVar("_coconut_typevar_E_3", infer_variance=True)  #305 (line in Coconut source)

@_coconut_tco  #311 (line in Coconut source)
def setStderr(  #305 (line in Coconut source)
    spec: StreamSpec[_coconut_typevar_E_3],  #306 (line in Coconut source)
    pc: _coconut.typing.Union[ProcessConfig[_coconut_typevar_I_3, _coconut_typevar_O_3, T.Any], str]  #307 (line in Coconut source)
    ) -> ProcessConfig[_coconut_typevar_I_3, _coconut_typevar_O_3, _coconut_typevar_E_3]:  #308 (line in Coconut source)
    """
    setStderr :: StreamSpec 'STOutput stderr -> ProcessConfig stdin stdout stderr0 -> ProcessConfig stdin stdout stderr
    """  #311 (line in Coconut source)
    return _coconut_tail_call_of(_config(pc)._replace)(pcStderr=spec)  #312 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setStderr)  #305 (line in Coconut source)


_coconut_typevar_I_4 = _coconut.typing.TypeVar("_coconut_typevar_I_4", infer_variance=True)  #315 (line in Coconut source)
_coconut_typevar_O_4 = _coconut.typing.TypeVar("_coconut_typevar_O_4", infer_variance=True)  #315 (line in Coconut source)
_coconut_typevar_E_4 = _coconut.typing.TypeVar("_coconut_typevar_E_4", infer_variance=True)  #315 (line in Coconut source)

@_coconut_tco  #319 (line in Coconut source)
def _set(  #315 (line in Coconut source)
    pc: _coconut.typing.Union[ProcessConfig[_coconut_typevar_I_4, _coconut_typevar_O_4, _coconut_typevar_E_4], str],  #316 (line in Coconut source)
    **fields: T.Any  #317 (line in Coconut source)
    ) -> ProcessConfig[_coconut_typevar_I_4, _coconut_typevar_O_4, _coconut_typevar_E_4]:  #318 (line in Coconut source)
    _coconut_where_config_0 = _config(pc)  #320 (line in Coconut source)


    return _coconut_tail_call_of(_coconut_where_config_0._replace)(pcProcess=_coconut_where_config_0.pcProcess._replace(**fields))  #319 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_set)  #315 (line in Coconut source)


_coconut_typevar_I_5 = _coconut.typing.TypeVar("_coconut_typevar_I_5", infer_variance=True)  #323 (line in Coconut source)
_coconut_typevar_O_5 = _coconut.typing.TypeVar("_coconut_typevar_O_5", infer_variance=True)  #323 (line in Coconut source)
_coconut_typevar_E_5 = _coconut.typing.TypeVar("_coconut_typevar_E_5", infer_variance=True)  #323 (line in Coconut source)

@_coconut_tco  #329 (line in Coconut source)
def setWorkingDir(  #323 (line in Coconut source)
    path: str,  #324 (line in Coconut source)
    pc: _coconut.typing.Union[ProcessConfig[_coconut_typevar_I_5, _coconut_typevar_O_5, _coconut_typevar_E_5], str]  #325 (line in Coconut source)
    ) -> ProcessConfig[_coconut_typevar_I_5, _coconut_typevar_O_5, _coconut_typevar_E_5]:  #326 (line in Coconut source)
    """
    setWorkingDir :: FilePath -> ProcessConfig stdin stdout stderr -> ProcessConfig stdin stdout stderr
    """  #329 (line in Coconut source)
    return _coconut_tail_call_of(_set)(pc, cwd=Just(path))  #330 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setWorkingDir)  #323 (line in Coconut source)


_coconut_typevar_I_6 = _coconut.typing.TypeVar("_coconut_typevar_I_6", infer_variance=True)  #333 (line in Coconut source)
_coconut_typevar_O_6 = _coconut.typing.TypeVar("_coconut_typevar_O_6", infer_variance=True)  #333 (line in Coconut source)
_coconut_typevar_E_6 = _coconut.typing.TypeVar("_coconut_typevar_E_6", infer_variance=True)  #333 (line in Coconut source)

@_coconut_tco  #336 (line in Coconut source)
def setWorkingDirInherit(pc: ProcessConfig[_coconut_typevar_I_6, _coconut_typevar_O_6, _coconut_typevar_E_6]) -> ProcessConfig[_coconut_typevar_I_6, _coconut_typevar_O_6, _coconut_typevar_E_6]:  #333 (line in Coconut source)
    """
    setWorkingDirInherit :: ProcessConfig stdin stdout stderr -> ProcessConfig stdin stdout stderr
    """  #336 (line in Coconut source)
    return _coconut_tail_call_of(_set)(pc, cwd=nothing)  #337 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setWorkingDirInherit)  #333 (line in Coconut source)


_coconut_typevar_I_7 = _coconut.typing.TypeVar("_coconut_typevar_I_7", infer_variance=True)  #340 (line in Coconut source)
_coconut_typevar_O_7 = _coconut.typing.TypeVar("_coconut_typevar_O_7", infer_variance=True)  #340 (line in Coconut source)
_coconut_typevar_E_7 = _coconut.typing.TypeVar("_coconut_typevar_E_7", infer_variance=True)  #340 (line in Coconut source)

@_coconut_tco  #347 (line in Coconut source)
def setEnv(  #340 (line in Coconut source)
    env: T.Any,  #341 (line in Coconut source)
    pc: _coconut.typing.Union[ProcessConfig[_coconut_typevar_I_7, _coconut_typevar_O_7, _coconut_typevar_E_7], str]  #342 (line in Coconut source)
    ) -> ProcessConfig[_coconut_typevar_I_7, _coconut_typevar_O_7, _coconut_typevar_E_7]:  #343 (line in Coconut source)
    """
    setEnv :: [(String, String)] -> ProcessConfig stdin stdout stderr -> ProcessConfig stdin stdout stderr
    -- all of the environment, as pairs or a dict
    """  #347 (line in Coconut source)
    return _coconut_tail_call_of(_set)(pc, env=Just(env))  #348 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setEnv)  #340 (line in Coconut source)


_coconut_typevar_I_8 = _coconut.typing.TypeVar("_coconut_typevar_I_8", infer_variance=True)  #351 (line in Coconut source)
_coconut_typevar_O_8 = _coconut.typing.TypeVar("_coconut_typevar_O_8", infer_variance=True)  #351 (line in Coconut source)
_coconut_typevar_E_8 = _coconut.typing.TypeVar("_coconut_typevar_E_8", infer_variance=True)  #351 (line in Coconut source)

@_coconut_tco  #354 (line in Coconut source)
def setEnvInherit(pc: ProcessConfig[_coconut_typevar_I_8, _coconut_typevar_O_8, _coconut_typevar_E_8]) -> ProcessConfig[_coconut_typevar_I_8, _coconut_typevar_O_8, _coconut_typevar_E_8]:  #351 (line in Coconut source)
    """
    setEnvInherit :: ProcessConfig stdin stdout stderr -> ProcessConfig stdin stdout stderr
    """  #354 (line in Coconut source)
    return _coconut_tail_call_of(_set)(pc, env=nothing)  #355 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setEnvInherit)  #351 (line in Coconut source)


_coconut_typevar_I_9 = _coconut.typing.TypeVar("_coconut_typevar_I_9", infer_variance=True)  #358 (line in Coconut source)
_coconut_typevar_O_9 = _coconut.typing.TypeVar("_coconut_typevar_O_9", infer_variance=True)  #358 (line in Coconut source)
_coconut_typevar_E_9 = _coconut.typing.TypeVar("_coconut_typevar_E_9", infer_variance=True)  #358 (line in Coconut source)

@_coconut_tco  #364 (line in Coconut source)
def setCloseFds(  #358 (line in Coconut source)
    x: bool,  #359 (line in Coconut source)
    pc: _coconut.typing.Union[ProcessConfig[_coconut_typevar_I_9, _coconut_typevar_O_9, _coconut_typevar_E_9], str]  #360 (line in Coconut source)
    ) -> ProcessConfig[_coconut_typevar_I_9, _coconut_typevar_O_9, _coconut_typevar_E_9]:  #361 (line in Coconut source)
    """
    setCloseFds :: Bool -> ProcessConfig stdin stdout stderr -> ProcessConfig stdin stdout stderr
    """  #364 (line in Coconut source)
    return _coconut_tail_call_of(_set)(pc, close_fds=x)  #365 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setCloseFds)  #358 (line in Coconut source)


_coconut_typevar_I_10 = _coconut.typing.TypeVar("_coconut_typevar_I_10", infer_variance=True)  #368 (line in Coconut source)
_coconut_typevar_O_10 = _coconut.typing.TypeVar("_coconut_typevar_O_10", infer_variance=True)  #368 (line in Coconut source)
_coconut_typevar_E_10 = _coconut.typing.TypeVar("_coconut_typevar_E_10", infer_variance=True)  #368 (line in Coconut source)

@_coconut_tco  #374 (line in Coconut source)
def setCreateGroup(  #368 (line in Coconut source)
    x: bool,  #369 (line in Coconut source)
    pc: _coconut.typing.Union[ProcessConfig[_coconut_typevar_I_10, _coconut_typevar_O_10, _coconut_typevar_E_10], str]  #370 (line in Coconut source)
    ) -> ProcessConfig[_coconut_typevar_I_10, _coconut_typevar_O_10, _coconut_typevar_E_10]:  #371 (line in Coconut source)
    """
    setCreateGroup :: Bool -> ProcessConfig stdin stdout stderr -> ProcessConfig stdin stdout stderr
    """  #374 (line in Coconut source)
    return _coconut_tail_call_of(_set)(pc, create_group=x)  #375 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setCreateGroup)  #368 (line in Coconut source)


_coconut_typevar_I_11 = _coconut.typing.TypeVar("_coconut_typevar_I_11", infer_variance=True)  #378 (line in Coconut source)
_coconut_typevar_O_11 = _coconut.typing.TypeVar("_coconut_typevar_O_11", infer_variance=True)  #378 (line in Coconut source)
_coconut_typevar_E_11 = _coconut.typing.TypeVar("_coconut_typevar_E_11", infer_variance=True)  #378 (line in Coconut source)

@_coconut_tco  #384 (line in Coconut source)
def setNewSession(  #378 (line in Coconut source)
    x: bool,  #379 (line in Coconut source)
    pc: _coconut.typing.Union[ProcessConfig[_coconut_typevar_I_11, _coconut_typevar_O_11, _coconut_typevar_E_11], str]  #380 (line in Coconut source)
    ) -> ProcessConfig[_coconut_typevar_I_11, _coconut_typevar_O_11, _coconut_typevar_E_11]:  #381 (line in Coconut source)
    """
    setNewSession :: Bool -> ProcessConfig stdin stdout stderr -> ProcessConfig stdin stdout stderr
    """  #384 (line in Coconut source)
    return _coconut_tail_call_of(_set)(pc, new_session=x)  #385 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setNewSession)  #378 (line in Coconut source)


_coconut_typevar_I_12 = _coconut.typing.TypeVar("_coconut_typevar_I_12", infer_variance=True)  #388 (line in Coconut source)
_coconut_typevar_O_12 = _coconut.typing.TypeVar("_coconut_typevar_O_12", infer_variance=True)  #388 (line in Coconut source)
_coconut_typevar_E_12 = _coconut.typing.TypeVar("_coconut_typevar_E_12", infer_variance=True)  #388 (line in Coconut source)

@_coconut_tco  #394 (line in Coconut source)
def setChildGroup(  #388 (line in Coconut source)
    group: int,  #389 (line in Coconut source)
    pc: _coconut.typing.Union[ProcessConfig[_coconut_typevar_I_12, _coconut_typevar_O_12, _coconut_typevar_E_12], str]  #390 (line in Coconut source)
    ) -> ProcessConfig[_coconut_typevar_I_12, _coconut_typevar_O_12, _coconut_typevar_E_12]:  #391 (line in Coconut source)
    """
    setChildGroup :: GroupID -> ProcessConfig stdin stdout stderr -> ProcessConfig stdin stdout stderr
    """  #394 (line in Coconut source)
    return _coconut_tail_call_of(_set)(pc, child_group=Just(group))  #395 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setChildGroup)  #388 (line in Coconut source)


_coconut_typevar_I_13 = _coconut.typing.TypeVar("_coconut_typevar_I_13", infer_variance=True)  #398 (line in Coconut source)
_coconut_typevar_O_13 = _coconut.typing.TypeVar("_coconut_typevar_O_13", infer_variance=True)  #398 (line in Coconut source)
_coconut_typevar_E_13 = _coconut.typing.TypeVar("_coconut_typevar_E_13", infer_variance=True)  #398 (line in Coconut source)

@_coconut_tco  #401 (line in Coconut source)
def setChildGroupInherit(pc: ProcessConfig[_coconut_typevar_I_13, _coconut_typevar_O_13, _coconut_typevar_E_13]) -> ProcessConfig[_coconut_typevar_I_13, _coconut_typevar_O_13, _coconut_typevar_E_13]:  #398 (line in Coconut source)
    """
    setChildGroupInherit :: ProcessConfig stdin stdout stderr -> ProcessConfig stdin stdout stderr
    """  #401 (line in Coconut source)
    return _coconut_tail_call_of(_set)(pc, child_group=nothing)  #402 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setChildGroupInherit)  #398 (line in Coconut source)


_coconut_typevar_I_14 = _coconut.typing.TypeVar("_coconut_typevar_I_14", infer_variance=True)  #405 (line in Coconut source)
_coconut_typevar_O_14 = _coconut.typing.TypeVar("_coconut_typevar_O_14", infer_variance=True)  #405 (line in Coconut source)
_coconut_typevar_E_14 = _coconut.typing.TypeVar("_coconut_typevar_E_14", infer_variance=True)  #405 (line in Coconut source)

@_coconut_tco  #411 (line in Coconut source)
def setChildUser(  #405 (line in Coconut source)
    user: int,  #406 (line in Coconut source)
    pc: _coconut.typing.Union[ProcessConfig[_coconut_typevar_I_14, _coconut_typevar_O_14, _coconut_typevar_E_14], str]  #407 (line in Coconut source)
    ) -> ProcessConfig[_coconut_typevar_I_14, _coconut_typevar_O_14, _coconut_typevar_E_14]:  #408 (line in Coconut source)
    """
    setChildUser :: UserID -> ProcessConfig stdin stdout stderr -> ProcessConfig stdin stdout stderr
    """  #411 (line in Coconut source)
    return _coconut_tail_call_of(_set)(pc, child_user=Just(user))  #412 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setChildUser)  #405 (line in Coconut source)


_coconut_typevar_I_15 = _coconut.typing.TypeVar("_coconut_typevar_I_15", infer_variance=True)  #415 (line in Coconut source)
_coconut_typevar_O_15 = _coconut.typing.TypeVar("_coconut_typevar_O_15", infer_variance=True)  #415 (line in Coconut source)
_coconut_typevar_E_15 = _coconut.typing.TypeVar("_coconut_typevar_E_15", infer_variance=True)  #415 (line in Coconut source)

@_coconut_tco  #418 (line in Coconut source)
def setChildUserInherit(pc: ProcessConfig[_coconut_typevar_I_15, _coconut_typevar_O_15, _coconut_typevar_E_15]) -> ProcessConfig[_coconut_typevar_I_15, _coconut_typevar_O_15, _coconut_typevar_E_15]:  #415 (line in Coconut source)
    """
    setChildUserInherit :: ProcessConfig stdin stdout stderr -> ProcessConfig stdin stdout stderr
    """  #418 (line in Coconut source)
    return _coconut_tail_call_of(_set)(pc, child_user=nothing)  #419 (line in Coconut source)


# Processes:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setChildUserInherit)  #415 (line in Coconut source)


_coconut_typevar_I_16 = _coconut.typing.TypeVar("_coconut_typevar_I_16", infer_variance=True)  #425 (line in Coconut source)
_coconut_typevar_O_16 = _coconut.typing.TypeVar("_coconut_typevar_O_16", infer_variance=True)  #425 (line in Coconut source)
_coconut_typevar_E_16 = _coconut.typing.TypeVar("_coconut_typevar_E_16", infer_variance=True)  #425 (line in Coconut source)
if TYPE_CHECKING:  #425 (line in Coconut source)
    class _coconut_data_fields_Process(_coconut.typing.Tuple['ProcessConfig[T.Any, T.Any, T.Any]', '_coconut_typevar_I_16', '_coconut_typevar_O_16', '_coconut_typevar_E_16', 'ProcessHandle', 'TMVar[ExitCode]', 'IO[T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_I_16, _coconut_typevar_O_16, _coconut_typevar_E_16]):  #425 (line in Coconut source)
        __match_args__ = ('processConfig', 'processStdin', 'processStdout', 'processStderr', 'unsafeProcessHandle', 'processExitCode', 'processCleanup')  #425 (line in Coconut source)
        def __new__(cls,  #425 (line in Coconut source)
            processConfig: 'ProcessConfig[T.Any, T.Any, T.Any]',  #426 (line in Coconut source)
            processStdin: '_coconut_typevar_I_16',  #427 (line in Coconut source)
            processStdout: '_coconut_typevar_O_16',  #428 (line in Coconut source)
            processStderr: '_coconut_typevar_E_16',  #429 (line in Coconut source)
            unsafeProcessHandle: 'ProcessHandle',  #430 (line in Coconut source)
            processExitCode: 'TMVar[ExitCode]',  #431 (line in Coconut source)
            processCleanup: 'IO[T.Any]'):  #432 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #425 (line in Coconut source)
        @_coconut.property  #425 (line in Coconut source)
        def processConfig(self) -> 'ProcessConfig[T.Any, T.Any, T.Any]':  #425 (line in Coconut source)
            raise _coconut.NotImplementedError()  #425 (line in Coconut source)
        @_coconut.property  #425 (line in Coconut source)
        def processStdin(self) -> '_coconut_typevar_I_16':  #425 (line in Coconut source)
            raise _coconut.NotImplementedError()  #425 (line in Coconut source)
        @_coconut.property  #425 (line in Coconut source)
        def processStdout(self) -> '_coconut_typevar_O_16':  #425 (line in Coconut source)
            raise _coconut.NotImplementedError()  #425 (line in Coconut source)
        @_coconut.property  #425 (line in Coconut source)
        def processStderr(self) -> '_coconut_typevar_E_16':  #425 (line in Coconut source)
            raise _coconut.NotImplementedError()  #425 (line in Coconut source)
        @_coconut.property  #425 (line in Coconut source)
        def unsafeProcessHandle(self) -> 'ProcessHandle':  #425 (line in Coconut source)
            raise _coconut.NotImplementedError()  #425 (line in Coconut source)
        @_coconut.property  #425 (line in Coconut source)
        def processExitCode(self) -> 'TMVar[ExitCode]':  #425 (line in Coconut source)
            raise _coconut.NotImplementedError()  #425 (line in Coconut source)
        @_coconut.property  #425 (line in Coconut source)
        def processCleanup(self) -> 'IO[T.Any]':  #425 (line in Coconut source)
            raise _coconut.NotImplementedError()  #425 (line in Coconut source)
else:  #425 (line in Coconut source)
    class _coconut_data_fields_Process(_coconut.NamedTuple("Process", [("processConfig", 'ProcessConfig[T.Any, T.Any, T.Any]'), ("processStdin", '_coconut_typevar_I_16'), ("processStdout", '_coconut_typevar_O_16'), ("processStderr", '_coconut_typevar_E_16'), ("unsafeProcessHandle", 'ProcessHandle'), ("processExitCode", 'TMVar[ExitCode]'), ("processCleanup", 'IO[T.Any]')]), _coconut.typing.Generic[_coconut_typevar_I_16, _coconut_typevar_O_16, _coconut_typevar_E_16]):  #425 (line in Coconut source)
        __slots__ = ()  #425 (line in Coconut source)
class Process(_coconut_data_fields_Process[_coconut_typevar_I_16, _coconut_typevar_O_16, _coconut_typevar_E_16], _coconut.typing.Generic[_coconut_typevar_I_16, _coconut_typevar_O_16, _coconut_typevar_E_16]):  #425 (line in Coconut source)
    """
    data Process stdin stdout stderr
    -- a process that's been started
    """  #437 (line in Coconut source)
    __slots__ = ()  #425 (line in Coconut source)
    _coconut_is_data = True  #425 (line in Coconut source)
    __match_args__ = ('processConfig', 'processStdin', 'processStdout', 'processStderr', 'unsafeProcessHandle', 'processExitCode', 'processCleanup')  #425 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #425 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #425 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #425 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #425 (line in Coconut source)
    def __eq__(self, other):  #425 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #425 (line in Coconut source)
    def __hash__(self):  #425 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #425 (line in Coconut source)
    if not TYPE_CHECKING:  #425 (line in Coconut source)
        processConfig: ProcessConfig[T.Any, T.Any, T.Any]  #425 (line in Coconut source)
        processStdin: _coconut_typevar_I_16  #425 (line in Coconut source)
        processStdout: _coconut_typevar_O_16  #425 (line in Coconut source)
        processStderr: _coconut_typevar_E_16  #425 (line in Coconut source)
        unsafeProcessHandle: ProcessHandle  #425 (line in Coconut source)
        processExitCode: TMVar[ExitCode]  #425 (line in Coconut source)
        processCleanup: IO[T.Any]  #425 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #425 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #425 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #425 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #425 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (processConfig, processStdin, processStdout, processStderr, unsafeProcessHandle, processExitCode, processCleanup,) = _coconut.data_field_getters(7)  #425 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #425 (line in Coconut source)

    def __repr__(self) -> str:  #438 (line in Coconut source)
        return f"<Process {self.unsafeProcessHandle.popen.pid}>"  #438 (line in Coconut source)


    #: unsafeProcessHandle :: Process stdin stdout stderr -> ProcessHandle

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('processConfig', 'processStdin', 'processStdout', 'processStderr', 'unsafeProcessHandle', 'processExitCode', 'processCleanup'))  #438 (line in Coconut source)

unsafeProcessHandle = ((lambda _coconut_obj: _coconut_obj.unsafeProcessHandle) if TYPE_CHECKING else _coconut.operator.attrgetter("unsafeProcessHandle"))  #442 (line in Coconut source)


_coconut_typevar_I_17 = _coconut.typing.TypeVar("_coconut_typevar_I_17", infer_variance=True)  #445 (line in Coconut source)

def getStdin(p: Process[_coconut_typevar_I_17, T.Any, T.Any]) -> _coconut_typevar_I_17:  #445 (line in Coconut source)
    """
    getStdin :: Process stdin stdout stderr -> stdin
    """  #448 (line in Coconut source)
    return p.processStdin  #449 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getStdin)  #445 (line in Coconut source)


_coconut_typevar_O_17 = _coconut.typing.TypeVar("_coconut_typevar_O_17", infer_variance=True)  #452 (line in Coconut source)

def getStdout(p: Process[T.Any, _coconut_typevar_O_17, T.Any]) -> _coconut_typevar_O_17:  #452 (line in Coconut source)
    """
    getStdout :: Process stdin stdout stderr -> stdout
    """  #455 (line in Coconut source)
    return p.processStdout  #456 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getStdout)  #452 (line in Coconut source)


_coconut_typevar_E_17 = _coconut.typing.TypeVar("_coconut_typevar_E_17", infer_variance=True)  #459 (line in Coconut source)

def getStderr(p: Process[T.Any, T.Any, _coconut_typevar_E_17]) -> _coconut_typevar_E_17:  #459 (line in Coconut source)
    """
    getStderr :: Process stdin stdout stderr -> stderr
    """  #462 (line in Coconut source)
    return p.processStderr  #463 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getStderr)  #459 (line in Coconut source)


@_coconut_tco  #466 (line in Coconut source)
def getPid(p: Process[T.Any, T.Any, T.Any]) -> IO[Maybe[int]]:  #466 (line in Coconut source)
    """
    getPid :: Process stdin stdout stderr -> IO (Maybe Pid)
    """  #469 (line in Coconut source)
    return _coconut_tail_call_of(_P.getPid)(p.unsafeProcessHandle)  #470 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getPid)  #466 (line in Coconut source)


_coconut_typevar_I_18 = _coconut.typing.TypeVar("_coconut_typevar_I_18", infer_variance=True)  #473 (line in Coconut source)
_coconut_typevar_O_18 = _coconut.typing.TypeVar("_coconut_typevar_O_18", infer_variance=True)  #473 (line in Coconut source)
_coconut_typevar_E_18 = _coconut.typing.TypeVar("_coconut_typevar_E_18", infer_variance=True)  #473 (line in Coconut source)

@_coconut_tco  #478 (line in Coconut source)
def startProcess(pc: _coconut.typing.Union[ProcessConfig[_coconut_typevar_I_18, _coconut_typevar_O_18, _coconut_typevar_E_18], str]) -> IO[Process[_coconut_typevar_I_18, _coconut_typevar_O_18, _coconut_typevar_E_18]]:  #473 (line in Coconut source)
    """
    startProcess :: MonadIO m => ProcessConfig stdin stdout stderr -> m (Process stdin stdout stderr)
    -- stopProcess has to be called on it at some point; withProcessWait and
    --  withProcessTerm do that by themselves
    """  #478 (line in Coconut source)
    _coconut_where_config_1 = _config(pc)  #484 (line in Coconut source)


    @_coconut_tco  #479 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #479 (line in Coconut source)
    def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #479 (line in Coconut source)
        if TYPE_CHECKING:  #479 (line in Coconut source)
            _coconut_match_set_name_h_in = _coconut_sentinel  #479 (line in Coconut source)
            _coconut_match_set_name_h_out = _coconut_sentinel  #479 (line in Coconut source)
            _coconut_match_set_name_h_err = _coconut_sentinel  #479 (line in Coconut source)
            _coconut_match_set_name_ph = _coconut_sentinel  #479 (line in Coconut source)
            h_in = _coconut_sentinel  #479 (line in Coconut source)
            h_out = _coconut_sentinel  #479 (line in Coconut source)
            h_err = _coconut_sentinel  #479 (line in Coconut source)
            ph = _coconut_sentinel  #479 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #479 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #479 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #479 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((h_in, h_out, h_err, ph))', _coconut_match_args, _coconut_match_kwargs)  #479 (line in Coconut source)
        _coconut_match_temp_7 = _coconut_match_args[0]  #479 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_7) == 4)):  #479 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((h_in, h_out, h_err, ph))', _coconut_match_args, _coconut_match_kwargs)  #479 (line in Coconut source)
        _coconut_match_set_name_h_in = _coconut_match_temp_7[0]  #479 (line in Coconut source)
        _coconut_match_set_name_h_out = _coconut_match_temp_7[1]  #479 (line in Coconut source)
        _coconut_match_set_name_h_err = _coconut_match_temp_7[2]  #479 (line in Coconut source)
        _coconut_match_set_name_ph = _coconut_match_temp_7[3]  #479 (line in Coconut source)
        if _coconut_match_kwargs:  #479 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((h_in, h_out, h_err, ph))', _coconut_match_args, _coconut_match_kwargs)  #479 (line in Coconut source)
        h_in = _coconut_match_set_name_h_in  #479 (line in Coconut source)
        h_out = _coconut_match_set_name_h_out  #479 (line in Coconut source)
        h_err = _coconut_match_set_name_h_err  #479 (line in Coconut source)
        ph = _coconut_match_set_name_ph  #479 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)):  #479 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((h_in, h_out, h_err, ph))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #479 (line in Coconut source)
        return _coconut_tail_call_of(_set_up)(_coconut_where_config_1, (h_in, h_out, h_err), ph)  #483 (line in Coconut source)

    return _coconut_tail_call_of(mask_)(  #479 (line in Coconut source)
        (bind)  #483 (line in Coconut source)
        (createProcess(_coconut_where_config_1.pcProcess._replace(  #479 (line in Coconut source)
        std_in=_coconut_where_config_1.pcStdin.ssStream,  #480 (line in Coconut source)
        std_out=_coconut_where_config_1.pcStdout.ssStream,  #481 (line in Coconut source)
        std_err=_coconut_where_config_1.pcStderr.ssStream)), (_coconut_lambda_1)))  #482 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(startProcess)  #473 (line in Coconut source)


@_coconut_tco  #487 (line in Coconut source)
def _set_up(  #487 (line in Coconut source)
    config: ProcessConfig[T.Any, T.Any, T.Any],  #488 (line in Coconut source)
    pipes: T.Any,  #489 (line in Coconut source)
    ph: ProcessHandle  #490 (line in Coconut source)
    ) -> IO[Process[T.Any, T.Any, T.Any]]:  #491 (line in Coconut source)
    def _coconut_lambda_builder_1(_coconut_lambda_locals_1, _coconut_lambda_refs_1):  #492 (line in Coconut source)
        if TYPE_CHECKING:  #492 (line in Coconut source)
            code = _coconut.typing.cast(_coconut.typing.Any, None)  #492 (line in Coconut source)
        else:  #492 (line in Coconut source)
            try: code = _coconut_lambda_locals_1['code'] if 'code' in _coconut_lambda_locals_1 else _coconut_lambda_refs_1()[0]()  #492 (line in Coconut source)
            except _coconut.NameError: pass  #492 (line in Coconut source)
        if TYPE_CHECKING:  #492 (line in Coconut source)
            _coconut_lambda_2 = (lambda _coconut_lambda_arg_0: ([(Process(  #501 (line in Coconut source)
                        config, streams[0], streams[1], streams[2], ph, code, cleanup)) for  #502 (line in Coconut source)
                    [streams, cleanup] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #501 (line in Coconut source)
        else:  #492 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #492 (line in Coconut source)
            def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #492 (line in Coconut source)
                if TYPE_CHECKING:  #492 (line in Coconut source)
                    _coconut_match_set_name_streams = _coconut_sentinel  #492 (line in Coconut source)
                    _coconut_match_set_name_cleanup = _coconut_sentinel  #492 (line in Coconut source)
                    streams = _coconut_sentinel  #492 (line in Coconut source)
                    cleanup = _coconut_sentinel  #492 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #501 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #492 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #492 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((streams, cleanup))', _coconut_match_args, _coconut_match_kwargs)  #492 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #492 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list) or _coconut.isinstance(_coconut_match_temp_8, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_8) == 2)):  #492 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((streams, cleanup))', _coconut_match_args, _coconut_match_kwargs)  #492 (line in Coconut source)
                _coconut_match_set_name_streams = _coconut_match_temp_8[0]  #492 (line in Coconut source)
                _coconut_match_set_name_cleanup = _coconut_match_temp_8[1]  #492 (line in Coconut source)
                if _coconut_match_kwargs:  #492 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((streams, cleanup))', _coconut_match_args, _coconut_match_kwargs)  #492 (line in Coconut source)
                streams = _coconut_match_set_name_streams  #492 (line in Coconut source)
                cleanup = _coconut_match_set_name_cleanup  #492 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_8, _coconut.str_like_types)):  #492 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((streams, cleanup))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #492 (line in Coconut source)
                return Process(  #501 (line in Coconut source)
                            config, streams[0], streams[1], streams[2], ph, code, cleanup)  #502 (line in Coconut source)

        return _coconut_lambda_2  #492 (line in Coconut source)
    return _coconut_tail_call_of((bind))(newEmptyTMVarIO, (lambda code:  #492 (line in Coconut source)
        ((fmap)(  #500 (line in Coconut source)
            ((lambda _coconut_lambda_arg_0: ([(Process(  #501 (line in Coconut source)
                config, streams[0], streams[1], streams[2], ph, code, cleanup)) for  #502 (line in Coconut source)
            [streams, cleanup] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_1(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: code, )))),  #501 (line in Coconut source)
        (seqM)(  #495 (line in Coconut source)
        # (this thread waits even for a process that's been terminated)
        forkIO((bind)(waitForProcess(ph), (lambda result: atomically(putTMVar(code, result))))),  #494 (line in Coconut source)
        _connected(  #495 (line in Coconut source)
            list(zip([config.pcStdin, config.pcStdout, config.pcStderr], pipes)),  #496 (line in Coconut source)
            config,  #497 (line in Coconut source)
            _stopped(code, ph)))))))  #498 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_set_up)  #487 (line in Coconut source)


@_coconut_tco  #508 (line in Coconut source)
def _connected(  #508 (line in Coconut source)
    specs: T.List[T.Any],  #509 (line in Coconut source)
    config: T.Any,  #510 (line in Coconut source)
    stop: IO[T.Any]  #511 (line in Coconut source)
    ) -> IO[(_coconut.typing.Tuple[T.List[T.Any], IO[T.Any]])]:  #512 (line in Coconut source)
    """What each of specs gives, and what undoes them all, which happens if one fails."""  #513 (line in Coconut source)
    @_coconut_tco  #514 (line in Coconut source)
    @_coconut_match_params('2 _coconut_match_arg_0, _coconut_match_arg_1')  #514 (line in Coconut source)
    def _coconut_lambda_3(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #514 (line in Coconut source)
        if TYPE_CHECKING:  #514 (line in Coconut source)
            _coconut_match_set_name_done = _coconut_sentinel  #514 (line in Coconut source)
            _coconut_match_set_name_cleanup = _coconut_sentinel  #514 (line in Coconut source)
            _coconut_match_set_name_spec = _coconut_sentinel  #514 (line in Coconut source)
            _coconut_match_set_name_pipe = _coconut_sentinel  #514 (line in Coconut source)
            done = _coconut_sentinel  #514 (line in Coconut source)
            cleanup = _coconut_sentinel  #514 (line in Coconut source)
            spec = _coconut_sentinel  #514 (line in Coconut source)
            pipe = _coconut_sentinel  #514 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #514 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #514 (line in Coconut source)
        if not (_coconut_match_args_len == 2):  #514 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((done, cleanup), (spec, pipe))', _coconut_match_args, _coconut_match_kwargs)  #514 (line in Coconut source)
        _coconut_match_temp_9 = _coconut_match_args[0]  #514 (line in Coconut source)
        _coconut_match_temp_10 = _coconut_match_args[1]  #514 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list) or _coconut.isinstance(_coconut_match_temp_9, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_9) == 2)):  #514 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((done, cleanup), (spec, pipe))', _coconut_match_args, _coconut_match_kwargs)  #514 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list) or _coconut.isinstance(_coconut_match_temp_10, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_10) == 2)):  #514 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((done, cleanup), (spec, pipe))', _coconut_match_args, _coconut_match_kwargs)  #514 (line in Coconut source)
        _coconut_match_set_name_done = _coconut_match_temp_9[0]  #514 (line in Coconut source)
        _coconut_match_set_name_cleanup = _coconut_match_temp_9[1]  #514 (line in Coconut source)
        _coconut_match_set_name_spec = _coconut_match_temp_10[0]  #514 (line in Coconut source)
        _coconut_match_set_name_pipe = _coconut_match_temp_10[1]  #514 (line in Coconut source)
        if _coconut_match_kwargs:  #514 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((done, cleanup), (spec, pipe))', _coconut_match_args, _coconut_match_kwargs)  #514 (line in Coconut source)
        done = _coconut_match_set_name_done  #514 (line in Coconut source)
        cleanup = _coconut_match_set_name_cleanup  #514 (line in Coconut source)
        spec = _coconut_match_set_name_spec  #514 (line in Coconut source)
        pipe = _coconut_match_set_name_pipe  #514 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_9, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_10, _coconut.str_like_types)):  #514 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((done, cleanup), (spec, pipe))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #514 (line in Coconut source)
        if TYPE_CHECKING:  #514 (line in Coconut source)
            _coconut_lambda_4 = (lambda _coconut_lambda_arg_0: ([(([*done, x], (finally_)(undo, cleanup))) for [x, undo] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #517 (line in Coconut source)
        else:  #514 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #514 (line in Coconut source)
            def _coconut_lambda_4(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #514 (line in Coconut source)
                if TYPE_CHECKING:  #514 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #514 (line in Coconut source)
                    _coconut_match_set_name_undo = _coconut_sentinel  #514 (line in Coconut source)
                    x = _coconut_sentinel  #514 (line in Coconut source)
                    undo = _coconut_sentinel  #514 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #517 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #514 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #514 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((x, undo))', _coconut_match_args, _coconut_match_kwargs)  #514 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0]  #514 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list) or _coconut.isinstance(_coconut_match_temp_11, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_11) == 2)):  #514 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((x, undo))', _coconut_match_args, _coconut_match_kwargs)  #514 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_11[0]  #514 (line in Coconut source)
                _coconut_match_set_name_undo = _coconut_match_temp_11[1]  #514 (line in Coconut source)
                if _coconut_match_kwargs:  #514 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((x, undo))', _coconut_match_args, _coconut_match_kwargs)  #514 (line in Coconut source)
                x = _coconut_match_set_name_x  #514 (line in Coconut source)
                undo = _coconut_match_set_name_undo  #514 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_11, _coconut.str_like_types)):  #514 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, undo))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #514 (line in Coconut source)
                return ([*done, x], (finally_)(undo, cleanup))  #517 (line in Coconut source)

        return _coconut_tail_call_of((fmap))(((lambda _coconut_lambda_arg_0: ([(([*done, x], (finally_)(undo, cleanup))) for [x, undo] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_4),  #517 (line in Coconut source)
                ((onException)(spec.ssCreate(config, pipe), cleanup)))  #516 (line in Coconut source)

    return _coconut_tail_call_of(foldM)((_coconut_lambda_3),  #514 (line in Coconut source)
        ([], stop),  #519 (line in Coconut source)
        specs)  #520 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_connected)  #508 (line in Coconut source)


@_coconut_tco  #524 (line in Coconut source)
def _stopped(code: TMVar[ExitCode], ph: ProcessHandle) -> IO[T.Any]:  #524 (line in Coconut source)
    """Terminates a process if it's running, and waits for it."""  #525 (line in Coconut source)
    return _coconut_tail_call_of((bind))(atomically(tryReadTMVar(code)),  #526 (line in Coconut source)
        (lambda found: IO.__pure__(()) if (isinstance)(found, Just) else (seqM)(terminateProcess(ph), atomically(  #527 (line in Coconut source)
            readTMVar(code)))))  #528 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_stopped)  #524 (line in Coconut source)


@_coconut_tco  #533 (line in Coconut source)
def stopProcess(p: Process[T.Any, T.Any, T.Any]) -> IO[Unit]:  #533 (line in Coconut source)
    """
    stopProcess :: MonadIO m => Process stdin stdout stderr -> m ()
    -- closes its pipes, and terminates it if it's still running
    """  #537 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(const(()), p.processCleanup)  #538 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stopProcess)  #533 (line in Coconut source)


_coconut_typevar_I_19 = _coconut.typing.TypeVar("_coconut_typevar_I_19", infer_variance=True)  #541 (line in Coconut source)
_coconut_typevar_O_19 = _coconut.typing.TypeVar("_coconut_typevar_O_19", infer_variance=True)  #541 (line in Coconut source)
_coconut_typevar_E_19 = _coconut.typing.TypeVar("_coconut_typevar_E_19", infer_variance=True)  #541 (line in Coconut source)
_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #541 (line in Coconut source)

@_coconut_tco  #548 (line in Coconut source)
def withProcessTerm(  #541 (line in Coconut source)
    pc: _coconut.typing.Union[ProcessConfig[_coconut_typevar_I_19, _coconut_typevar_O_19, _coconut_typevar_E_19], str],  #542 (line in Coconut source)
    action: _coconut.typing.Callable[[Process[_coconut_typevar_I_19, _coconut_typevar_O_19, _coconut_typevar_E_19]], IO[_coconut_typevar_A_4]]  #543 (line in Coconut source)
    ) -> IO[_coconut_typevar_A_4]:  #544 (line in Coconut source)
    """
    withProcessTerm :: MonadUnliftIO m => ProcessConfig stdin stdout stderr -> (Process stdin stdout stderr -> m a) -> m a
    -- terminates the process once action is done
    """  #548 (line in Coconut source)
    return _coconut_tail_call_of(bracket)(startProcess(pc), stopProcess, action)  #549 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withProcessTerm)  #541 (line in Coconut source)


_coconut_typevar_I_20 = _coconut.typing.TypeVar("_coconut_typevar_I_20", infer_variance=True)  #552 (line in Coconut source)
_coconut_typevar_O_20 = _coconut.typing.TypeVar("_coconut_typevar_O_20", infer_variance=True)  #552 (line in Coconut source)
_coconut_typevar_E_20 = _coconut.typing.TypeVar("_coconut_typevar_E_20", infer_variance=True)  #552 (line in Coconut source)
_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #552 (line in Coconut source)

@_coconut_tco  #559 (line in Coconut source)
def withProcessWait(  #552 (line in Coconut source)
    pc: _coconut.typing.Union[ProcessConfig[_coconut_typevar_I_20, _coconut_typevar_O_20, _coconut_typevar_E_20], str],  #553 (line in Coconut source)
    action: _coconut.typing.Callable[[Process[_coconut_typevar_I_20, _coconut_typevar_O_20, _coconut_typevar_E_20]], IO[_coconut_typevar_A_5]]  #554 (line in Coconut source)
    ) -> IO[_coconut_typevar_A_5]:  #555 (line in Coconut source)
    """
    withProcessWait :: MonadUnliftIO m => ProcessConfig stdin stdout stderr -> (Process stdin stdout stderr -> m a) -> m a
    -- waits for the process to finish once action is done
    """  #559 (line in Coconut source)
    return _coconut_tail_call_of(withProcessTerm)(pc, lambda p: (bind)(action(p), (lambda x: (fmap)(const(x), waitExitCode(p)))))  #560 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withProcessWait)  #552 (line in Coconut source)


_coconut_typevar_I_21 = _coconut.typing.TypeVar("_coconut_typevar_I_21", infer_variance=True)  #563 (line in Coconut source)
_coconut_typevar_O_21 = _coconut.typing.TypeVar("_coconut_typevar_O_21", infer_variance=True)  #563 (line in Coconut source)
_coconut_typevar_E_21 = _coconut.typing.TypeVar("_coconut_typevar_E_21", infer_variance=True)  #563 (line in Coconut source)
_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #563 (line in Coconut source)

@_coconut_tco  #570 (line in Coconut source)
def withProcessTerm_(  #563 (line in Coconut source)
    pc: _coconut.typing.Union[ProcessConfig[_coconut_typevar_I_21, _coconut_typevar_O_21, _coconut_typevar_E_21], str],  #564 (line in Coconut source)
    action: _coconut.typing.Callable[[Process[_coconut_typevar_I_21, _coconut_typevar_O_21, _coconut_typevar_E_21]], IO[_coconut_typevar_A_6]]  #565 (line in Coconut source)
    ) -> IO[_coconut_typevar_A_6]:  #566 (line in Coconut source)
    """
    withProcessTerm_ :: MonadUnliftIO m => ProcessConfig stdin stdout stderr -> (Process stdin stdout stderr -> m a) -> m a
    -- (being terminated counts as failing)
    """  #570 (line in Coconut source)
    return _coconut_tail_call_of(bracket)(startProcess(pc), lambda p: (finally_)(stopProcess(p), checkExitCode(p)), action)  #571 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withProcessTerm_)  #563 (line in Coconut source)


_coconut_typevar_I_22 = _coconut.typing.TypeVar("_coconut_typevar_I_22", infer_variance=True)  #574 (line in Coconut source)
_coconut_typevar_O_22 = _coconut.typing.TypeVar("_coconut_typevar_O_22", infer_variance=True)  #574 (line in Coconut source)
_coconut_typevar_E_22 = _coconut.typing.TypeVar("_coconut_typevar_E_22", infer_variance=True)  #574 (line in Coconut source)
_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #574 (line in Coconut source)

@_coconut_tco  #580 (line in Coconut source)
def withProcessWait_(  #574 (line in Coconut source)
    pc: _coconut.typing.Union[ProcessConfig[_coconut_typevar_I_22, _coconut_typevar_O_22, _coconut_typevar_E_22], str],  #575 (line in Coconut source)
    action: _coconut.typing.Callable[[Process[_coconut_typevar_I_22, _coconut_typevar_O_22, _coconut_typevar_E_22]], IO[_coconut_typevar_A_7]]  #576 (line in Coconut source)
    ) -> IO[_coconut_typevar_A_7]:  #577 (line in Coconut source)
    """
    withProcessWait_ :: MonadUnliftIO m => ProcessConfig stdin stdout stderr -> (Process stdin stdout stderr -> m a) -> m a
    """  #580 (line in Coconut source)
    return _coconut_tail_call_of(withProcessTerm)(pc, lambda p: (bind)(action(p), (lambda x: (fmap)(const(x), checkExitCode(p)))))  #581 (line in Coconut source)


# Exit codes:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withProcessWait_)  #574 (line in Coconut source)


class ExitCodeException(Exception):  #587 (line in Coconut source)
    """
    data ExitCodeException = ExitCodeException {
        eceExitCode :: ExitCode, eceProcessConfig :: ProcessConfig () () (), eceStdout :: ByteString, eceStderr :: ByteString
    }
    -- a process failed
    """  #593 (line in Coconut source)

    def __init__(  #595 (line in Coconut source)
        self,  #596 (line in Coconut source)
        eceExitCode: ExitCode,  #597 (line in Coconut source)
        eceProcessConfig: T.Any,  #598 (line in Coconut source)
        eceStdout: bytes=b"",  #599 (line in Coconut source)
        eceStderr: bytes=b""):  #600 (line in Coconut source)
        super().__init__(eceExitCode, eceProcessConfig, eceStdout, eceStderr)  #602 (line in Coconut source)
        self.eceExitCode = eceExitCode  # NOQA (an exception's fields)  #603 (line in Coconut source)
        self.eceProcessConfig = eceProcessConfig  # NOQA (an exception's fields)  #604 (line in Coconut source)
        self.eceStdout = eceStdout  # NOQA (an exception's fields)  #605 (line in Coconut source)
        self.eceStderr = eceStderr  # NOQA (an exception's fields)  #606 (line in Coconut source)


    def __str__(self) -> str:  #608 (line in Coconut source)
        # (without the environment, which could have secrets in it)
        return "".join([  #610 (line in Coconut source)
            f"Received {show(self.eceExitCode)} when running\n",  #611 (line in Coconut source)
            _described(self.eceProcessConfig.pcProcess._replace(env=nothing)),  #612 (line in Coconut source)
            "Standard output:\n\n" + self.eceStdout.decode(  #613 (line in Coconut source)
                errors="replace"  #614 (line in Coconut source)
            ) if self.eceStdout else "",  #615 (line in Coconut source)
            "Standard error:\n\n" + self.eceStderr.decode(  #616 (line in Coconut source)
                errors="replace"  #617 (line in Coconut source)
            ) if self.eceStderr else ""])  #618 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #610 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #610 (line in Coconut source)

def exitCodeExceptionNoOutput(  #622 (line in Coconut source)
    p: Process[T.Any, T.Any, T.Any],  #623 (line in Coconut source)
    code: ExitCode  #624 (line in Coconut source)
    ) -> ExitCodeException:  #625 (line in Coconut source)
    """
    exitCodeExceptionNoOutput :: Process stdin stdout stderr -> ExitCode -> ExitCodeException
    """  #628 (line in Coconut source)
    return ExitCodeException(code, p.processConfig)  #629 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(exitCodeExceptionNoOutput)  #622 (line in Coconut source)


@_coconut_tco  #632 (line in Coconut source)
def exitCodeExceptionWithOutput(  #632 (line in Coconut source)
    p: Process[T.Any, STM[bytes], STM[bytes]]  #633 (line in Coconut source)
    ) -> IO[ExitCodeException]:  #634 (line in Coconut source)
    """
    exitCodeExceptionWithOutput :: MonadIO m => Process stdin (STM ByteString) (STM ByteString) -> m ExitCodeException
    """  #637 (line in Coconut source)
    if TYPE_CHECKING:  #638 (line in Coconut source)
        _coconut_lambda_5 = (lambda _coconut_lambda_arg_0: ([(ExitCodeException(code, p.processConfig, out, err)) for [code, out, err] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #639 (line in Coconut source)
    else:  #638 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #638 (line in Coconut source)
        def _coconut_lambda_5(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #638 (line in Coconut source)
            if TYPE_CHECKING:  #638 (line in Coconut source)
                _coconut_match_set_name_code = _coconut_sentinel  #638 (line in Coconut source)
                _coconut_match_set_name_out = _coconut_sentinel  #638 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_sentinel  #638 (line in Coconut source)
                code = _coconut_sentinel  #638 (line in Coconut source)
                out = _coconut_sentinel  #638 (line in Coconut source)
                err = _coconut_sentinel  #638 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #638 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #638 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #638 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((code, out, err))', _coconut_match_args, _coconut_match_kwargs)  #638 (line in Coconut source)
            _coconut_match_temp_12 = _coconut_match_args[0]  #638 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list) or _coconut.isinstance(_coconut_match_temp_12, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_12) == 3)):  #638 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((code, out, err))', _coconut_match_args, _coconut_match_kwargs)  #638 (line in Coconut source)
            _coconut_match_set_name_code = _coconut_match_temp_12[0]  #638 (line in Coconut source)
            _coconut_match_set_name_out = _coconut_match_temp_12[1]  #638 (line in Coconut source)
            _coconut_match_set_name_err = _coconut_match_temp_12[2]  #638 (line in Coconut source)
            if _coconut_match_kwargs:  #638 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((code, out, err))', _coconut_match_args, _coconut_match_kwargs)  #638 (line in Coconut source)
            code = _coconut_match_set_name_code  #638 (line in Coconut source)
            out = _coconut_match_set_name_out  #638 (line in Coconut source)
            err = _coconut_match_set_name_err  #638 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_12, _coconut.str_like_types)):  #638 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((code, out, err))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #638 (line in Coconut source)
            return ExitCodeException(code, p.processConfig, out, err)  #639 (line in Coconut source)

    return _coconut_tail_call_of((fmap))(  #638 (line in Coconut source)
        ((lambda _coconut_lambda_arg_0: ([(ExitCodeException(code, p.processConfig, out, err)) for [code, out, err] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_5),  #639 (line in Coconut source)
        atomically(_all_of(waitExitCodeSTM(p), getStdout(p), getStderr(p))))  #638 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(exitCodeExceptionWithOutput)  #632 (line in Coconut source)


@_coconut_tco  #643 (line in Coconut source)
def waitExitCodeSTM(p: Process[T.Any, T.Any, T.Any]) -> STM[ExitCode]:  #643 (line in Coconut source)
    """
    waitExitCodeSTM :: Process stdin stdout stderr -> STM ExitCode
    """  #646 (line in Coconut source)
    return _coconut_tail_call_of(readTMVar)(p.processExitCode)  #647 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitExitCodeSTM)  #643 (line in Coconut source)


@_coconut_tco  #650 (line in Coconut source)
def waitExitCode(p: Process[T.Any, T.Any, T.Any]) -> IO[ExitCode]:  #650 (line in Coconut source)
    """
    waitExitCode :: MonadIO m => Process stdin stdout stderr -> m ExitCode
    """  #653 (line in Coconut source)
    return _coconut_tail_call_of(atomically)(waitExitCodeSTM(p))  #654 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitExitCode)  #650 (line in Coconut source)


@_coconut_tco  #657 (line in Coconut source)
def getExitCodeSTM(p: Process[T.Any, T.Any, T.Any]) -> STM[Maybe[ExitCode]]:  #657 (line in Coconut source)
    """
    getExitCodeSTM :: Process stdin stdout stderr -> STM (Maybe ExitCode)
    """  #660 (line in Coconut source)
    return _coconut_tail_call_of(tryReadTMVar)(p.processExitCode)  #661 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getExitCodeSTM)  #657 (line in Coconut source)


@_coconut_tco  #664 (line in Coconut source)
def getExitCode(p: Process[T.Any, T.Any, T.Any]) -> IO[Maybe[ExitCode]]:  #664 (line in Coconut source)
    """
    getExitCode :: MonadIO m => Process stdin stdout stderr -> m (Maybe ExitCode)
    -- Nothing if it's still running
    """  #668 (line in Coconut source)
    return _coconut_tail_call_of(atomically)(getExitCodeSTM(p))  #669 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getExitCode)  #664 (line in Coconut source)


@_coconut_tco  #672 (line in Coconut source)
def checkExitCodeSTM(p: Process[T.Any, T.Any, T.Any]) -> STM[Unit]:  #672 (line in Coconut source)
    """
    checkExitCodeSTM :: Process stdin stdout stderr -> STM ()
    """  #675 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(const(()), _checked(p, STM.__pure__(b""), STM.__pure__(b"")))  #676 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkExitCodeSTM)  #672 (line in Coconut source)


@_coconut_tco  #679 (line in Coconut source)
def checkExitCode(p: Process[T.Any, T.Any, T.Any]) -> IO[Unit]:  #679 (line in Coconut source)
    """
    checkExitCode :: MonadIO m => Process stdin stdout stderr -> m ()
    -- waits for the process, and throws an ExitCodeException if it failed
    """  #683 (line in Coconut source)
    return _coconut_tail_call_of(atomically)(checkExitCodeSTM(p))  #684 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkExitCode)  #679 (line in Coconut source)


@_coconut_tco  #687 (line in Coconut source)
def _checked(  #687 (line in Coconut source)
    p: Process[T.Any, T.Any, T.Any],  #688 (line in Coconut source)
    stdout: STM[bytes],  #689 (line in Coconut source)
    stderr: STM[bytes]  #690 (line in Coconut source)
    ) -> STM[(_coconut.typing.Tuple[bytes, bytes])]:  #691 (line in Coconut source)
    """The output of a process, unless it fails."""  #692 (line in Coconut source)
    @_coconut_tco  #693 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #693 (line in Coconut source)
    def _coconut_lambda_6(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #693 (line in Coconut source)
        if TYPE_CHECKING:  #693 (line in Coconut source)
            _coconut_match_set_name_code = _coconut_sentinel  #693 (line in Coconut source)
            _coconut_match_set_name_out = _coconut_sentinel  #693 (line in Coconut source)
            _coconut_match_set_name_err = _coconut_sentinel  #693 (line in Coconut source)
            code = _coconut_sentinel  #693 (line in Coconut source)
            out = _coconut_sentinel  #693 (line in Coconut source)
            err = _coconut_sentinel  #693 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #693 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #693 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #693 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((code, out, err))', _coconut_match_args, _coconut_match_kwargs)  #693 (line in Coconut source)
        _coconut_match_temp_13 = _coconut_match_args[0]  #693 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list) or _coconut.isinstance(_coconut_match_temp_13, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_13) == 3)):  #693 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((code, out, err))', _coconut_match_args, _coconut_match_kwargs)  #693 (line in Coconut source)
        _coconut_match_set_name_code = _coconut_match_temp_13[0]  #693 (line in Coconut source)
        _coconut_match_set_name_out = _coconut_match_temp_13[1]  #693 (line in Coconut source)
        _coconut_match_set_name_err = _coconut_match_temp_13[2]  #693 (line in Coconut source)
        if _coconut_match_kwargs:  #693 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((code, out, err))', _coconut_match_args, _coconut_match_kwargs)  #693 (line in Coconut source)
        code = _coconut_match_set_name_code  #693 (line in Coconut source)
        out = _coconut_match_set_name_out  #693 (line in Coconut source)
        err = _coconut_match_set_name_err  #693 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_13, _coconut.str_like_types)):  #693 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((code, out, err))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #693 (line in Coconut source)
        if (isinstance)(code, ExitSuccess):  #694 (line in Coconut source)
            return _coconut_tail_call_of(STM.__pure__)((out, err))  #694 (line in Coconut source)
        return _coconut_tail_call_of(throwSTM)(ExitCodeException(code, p.processConfig, out, err))  #695 (line in Coconut source)

    return _coconut_tail_call_of((bind))(_all_of(waitExitCodeSTM(p), stdout, stderr), (_coconut_lambda_6))  #693 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_checked)  #687 (line in Coconut source)


@_coconut_tco  #699 (line in Coconut source)
def _all_of(*stms: STM[T.Any]) -> STM[T.Any]:  #699 (line in Coconut source)
    return _coconut_tail_call_of(foldM)(lambda done, stm: (fmap)(lambda x: (*done, x), stm), (), stms)  #700 (line in Coconut source)


# Running a process to the end:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_all_of)  #699 (line in Coconut source)


@_coconut_tco  #706 (line in Coconut source)
def runProcess(pc: _coconut.typing.Union[ProcessConfig[T.Any, T.Any, T.Any], str]) -> IO[ExitCode]:  #706 (line in Coconut source)
    """
    runProcess :: MonadIO m => ProcessConfig stdin stdout stderr -> m ExitCode
    """  #709 (line in Coconut source)
    return _coconut_tail_call_of(withProcessTerm)(pc, waitExitCode)  #710 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runProcess)  #706 (line in Coconut source)


@_coconut_tco  #713 (line in Coconut source)
def runProcess_(pc: _coconut.typing.Union[ProcessConfig[T.Any, T.Any, T.Any], str]) -> IO[Unit]:  #713 (line in Coconut source)
    """
    runProcess_ :: MonadIO m => ProcessConfig stdin stdout stderr -> m ()
    """  #716 (line in Coconut source)
    return _coconut_tail_call_of(withProcessTerm)(pc, checkExitCode)  #717 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runProcess_)  #713 (line in Coconut source)


@_coconut_tco  #720 (line in Coconut source)
def readProcess(  #720 (line in Coconut source)
    pc: _coconut.typing.Union[ProcessConfig[T.Any, T.Any, T.Any], str]  #721 (line in Coconut source)
    ) -> IO[(_coconut.typing.Tuple[ExitCode, bytes, bytes])]:  #722 (line in Coconut source)
    """
    readProcess :: MonadIO m => ProcessConfig stdin stdoutIgnored stderrIgnored -> m (ExitCode, ByteString, ByteString)
    """  #725 (line in Coconut source)
    return _coconut_tail_call_of(withProcessTerm)(  #726 (line in Coconut source)
        _reading_both(pc),  #727 (line in Coconut source)
        lambda p: atomically(_all_of(waitExitCodeSTM(p), getStdout(p), getStderr(p))))  #728 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readProcess)  #720 (line in Coconut source)


@_coconut_tco  #732 (line in Coconut source)
def readProcess_(pc: _coconut.typing.Union[ProcessConfig[T.Any, T.Any, T.Any], str]) -> IO[(_coconut.typing.Tuple[bytes, bytes])]:  #732 (line in Coconut source)
    """
    readProcess_ :: MonadIO m => ProcessConfig stdin stdoutIgnored stderrIgnored -> m (ByteString, ByteString)
    """  #735 (line in Coconut source)
    return _coconut_tail_call_of(withProcessTerm)(  #736 (line in Coconut source)
        _reading_both(pc), lambda p: atomically(_checked(p, getStdout(p), getStderr(p))))  #737 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readProcess_)  #732 (line in Coconut source)


@_coconut_tco  #741 (line in Coconut source)
def _reading_both(pc: T.Any) -> ProcessConfig[T.Any, STM[bytes], STM[bytes]]:  #741 (line in Coconut source)
    return _coconut_tail_call_of((setStderr))(byteStringOutput,  #742 (line in Coconut source)
        (setStdout)(byteStringOutput, pc))  #744 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_reading_both)  #741 (line in Coconut source)


@_coconut_tco  #749 (line in Coconut source)
def readProcessStdout(  #749 (line in Coconut source)
    pc: _coconut.typing.Union[ProcessConfig[T.Any, T.Any, T.Any], str]  #750 (line in Coconut source)
    ) -> IO[(_coconut.typing.Tuple[ExitCode, bytes])]:  #751 (line in Coconut source)
    """
    readProcessStdout :: MonadIO m => ProcessConfig stdin stdoutIgnored stderr -> m (ExitCode, ByteString)
    """  #754 (line in Coconut source)
    return _coconut_tail_call_of(withProcessTerm)(  #755 (line in Coconut source)
        setStdout(byteStringOutput, pc),  #756 (line in Coconut source)
        lambda p: atomically(_all_of(waitExitCodeSTM(p), getStdout(p))))  #757 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readProcessStdout)  #749 (line in Coconut source)


@_coconut_tco  #761 (line in Coconut source)
def readProcessStdout_(pc: _coconut.typing.Union[ProcessConfig[T.Any, T.Any, T.Any], str]) -> IO[bytes]:  #761 (line in Coconut source)
    """
    readProcessStdout_ :: MonadIO m => ProcessConfig stdin stdoutIgnored stderr -> m ByteString
    """  #764 (line in Coconut source)
    def _coconut_lambda_builder_2(_coconut_lambda_locals_2, _coconut_lambda_refs_2):  #765 (line in Coconut source)
        if TYPE_CHECKING:  #765 (line in Coconut source)
            p = _coconut.typing.cast(_coconut.typing.Any, None)  #765 (line in Coconut source)
        else:  #765 (line in Coconut source)
            try: p = _coconut_lambda_locals_2['p'] if 'p' in _coconut_lambda_locals_2 else _coconut_lambda_refs_2()[0]()  #765 (line in Coconut source)
            except _coconut.NameError: pass  #765 (line in Coconut source)
        if TYPE_CHECKING:  #765 (line in Coconut source)
            _coconut_lambda_7 = (lambda _coconut_lambda_arg_0: ([(out) for [out, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #768 (line in Coconut source)
        else:  #765 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #765 (line in Coconut source)
            def _coconut_lambda_7(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #765 (line in Coconut source)
                if TYPE_CHECKING:  #765 (line in Coconut source)
                    _coconut_match_set_name_out = _coconut_sentinel  #765 (line in Coconut source)
                    out = _coconut_sentinel  #765 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #768 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #765 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #765 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((out, _))', _coconut_match_args, _coconut_match_kwargs)  #765 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0]  #765 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list) or _coconut.isinstance(_coconut_match_temp_14, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_14) == 2)):  #765 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((out, _))', _coconut_match_args, _coconut_match_kwargs)  #765 (line in Coconut source)
                _coconut_match_set_name_out = _coconut_match_temp_14[0]  #765 (line in Coconut source)
                if _coconut_match_kwargs:  #765 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((out, _))', _coconut_match_args, _coconut_match_kwargs)  #765 (line in Coconut source)
                out = _coconut_match_set_name_out  #765 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_14, _coconut.str_like_types)):  #765 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((out, _))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #765 (line in Coconut source)
                return out  #768 (line in Coconut source)

        return _coconut_lambda_7  #765 (line in Coconut source)
    return _coconut_tail_call_of(withProcessTerm)(  #765 (line in Coconut source)
        setStdout(byteStringOutput, pc),  #766 (line in Coconut source)
        lambda p: atomically(  #767 (line in Coconut source)
            (fmap)(((lambda _coconut_lambda_arg_0: ([(out) for [out, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_2(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: p, )))), _checked(p, getStdout(p), STM.__pure__(b"")))))  #768 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readProcessStdout_)  #761 (line in Coconut source)


@_coconut_tco  #773 (line in Coconut source)
def readProcessStderr(  #773 (line in Coconut source)
    pc: _coconut.typing.Union[ProcessConfig[T.Any, T.Any, T.Any], str]  #774 (line in Coconut source)
    ) -> IO[(_coconut.typing.Tuple[ExitCode, bytes])]:  #775 (line in Coconut source)
    """
    readProcessStderr :: MonadIO m => ProcessConfig stdin stdout stderrIgnored -> m (ExitCode, ByteString)
    """  #778 (line in Coconut source)
    return _coconut_tail_call_of(withProcessTerm)(  #779 (line in Coconut source)
        setStderr(byteStringOutput, pc),  #780 (line in Coconut source)
        lambda p: atomically(_all_of(waitExitCodeSTM(p), getStderr(p))))  #781 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readProcessStderr)  #773 (line in Coconut source)


@_coconut_tco  #785 (line in Coconut source)
def readProcessStderr_(pc: _coconut.typing.Union[ProcessConfig[T.Any, T.Any, T.Any], str]) -> IO[bytes]:  #785 (line in Coconut source)
    """
    readProcessStderr_ :: MonadIO m => ProcessConfig stdin stdout stderrIgnored -> m ByteString
    """  #788 (line in Coconut source)
    def _coconut_lambda_builder_3(_coconut_lambda_locals_3, _coconut_lambda_refs_3):  #789 (line in Coconut source)
        if TYPE_CHECKING:  #789 (line in Coconut source)
            p = _coconut.typing.cast(_coconut.typing.Any, None)  #789 (line in Coconut source)
        else:  #789 (line in Coconut source)
            try: p = _coconut_lambda_locals_3['p'] if 'p' in _coconut_lambda_locals_3 else _coconut_lambda_refs_3()[0]()  #789 (line in Coconut source)
            except _coconut.NameError: pass  #789 (line in Coconut source)
        if TYPE_CHECKING:  #789 (line in Coconut source)
            _coconut_lambda_8 = (lambda _coconut_lambda_arg_0: ([(err) for [_coconut_wildcard, err] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #792 (line in Coconut source)
        else:  #789 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #789 (line in Coconut source)
            def _coconut_lambda_8(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #789 (line in Coconut source)
                if TYPE_CHECKING:  #789 (line in Coconut source)
                    _coconut_match_set_name_err = _coconut_sentinel  #789 (line in Coconut source)
                    err = _coconut_sentinel  #789 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #792 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #789 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #789 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((_, err))', _coconut_match_args, _coconut_match_kwargs)  #789 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0]  #789 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list) or _coconut.isinstance(_coconut_match_temp_15, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_15) == 2)):  #789 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((_, err))', _coconut_match_args, _coconut_match_kwargs)  #789 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_match_temp_15[1]  #789 (line in Coconut source)
                if _coconut_match_kwargs:  #789 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((_, err))', _coconut_match_args, _coconut_match_kwargs)  #789 (line in Coconut source)
                err = _coconut_match_set_name_err  #789 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_15, _coconut.str_like_types)):  #789 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((_, err))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #789 (line in Coconut source)
                return err  #792 (line in Coconut source)

        return _coconut_lambda_8  #789 (line in Coconut source)
    return _coconut_tail_call_of(withProcessTerm)(  #789 (line in Coconut source)
        setStderr(byteStringOutput, pc),  #790 (line in Coconut source)
        lambda p: atomically(  #791 (line in Coconut source)
            (fmap)(((lambda _coconut_lambda_arg_0: ([(err) for [_coconut_wildcard, err] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_3(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: p, )))), _checked(p, STM.__pure__(b""), getStderr(p)))))  #792 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readProcessStderr_)  #785 (line in Coconut source)


@_coconut_tco  #797 (line in Coconut source)
def _interleaved(pc: T.Any) -> ProcessConfig[T.Any, STM[bytes], T.Any]:  #797 (line in Coconut source)
    """With its errors going wherever its output does."""  #798 (line in Coconut source)
    return _coconut_tail_call_of((setStderr))(useHandleOpen(_subprocess.STDOUT), pc)  #799 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_interleaved)  #797 (line in Coconut source)


@_coconut_tco  #802 (line in Coconut source)
def readProcessInterleaved(  #802 (line in Coconut source)
    pc: _coconut.typing.Union[ProcessConfig[T.Any, T.Any, T.Any], str]  #803 (line in Coconut source)
    ) -> IO[(_coconut.typing.Tuple[ExitCode, bytes])]:  #804 (line in Coconut source)
    """
    readProcessInterleaved :: MonadIO m => ProcessConfig stdin stdoutIgnored stderrIgnored -> m (ExitCode, ByteString)
    -- the output and errors together, in the order they were written
    """  #808 (line in Coconut source)
    return _coconut_tail_call_of(readProcessStdout)(_interleaved(pc))  #809 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readProcessInterleaved)  #802 (line in Coconut source)


@_coconut_tco  #812 (line in Coconut source)
def readProcessInterleaved_(pc: _coconut.typing.Union[ProcessConfig[T.Any, T.Any, T.Any], str]) -> IO[bytes]:  #812 (line in Coconut source)
    """
    readProcessInterleaved_ :: MonadIO m => ProcessConfig stdin stdoutIgnored stderrIgnored -> m ByteString
    """  #815 (line in Coconut source)
    return _coconut_tail_call_of(readProcessStdout_)(_interleaved(pc))  #816 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readProcessInterleaved_)  #812 (line in Coconut source)


__all__ = [  #819 (line in Coconut source)
    "Handle",  #820 (line in Coconut source)
    "ExitCode",  #821 (line in Coconut source)
    "ExitSuccess",  #822 (line in Coconut source)
    "ExitFailure",  #823 (line in Coconut source)
    "StdStream",  #824 (line in Coconut source)
    "Inherit",  #825 (line in Coconut source)
    "UseHandle",  #826 (line in Coconut source)
    "CreatePipe",  #827 (line in Coconut source)
    "NoStream",  #828 (line in Coconut source)
    "readProcess_",  #829 (line in Coconut source)
    "StreamSpec",  #830 (line in Coconut source)
    "mkStreamSpec",  #831 (line in Coconut source)
    "mkPipeStreamSpec",  #832 (line in Coconut source)
    "inherit",  #833 (line in Coconut source)
    "nullStream",  #834 (line in Coconut source)
    "closed",  #835 (line in Coconut source)
    "byteStringInput",  #836 (line in Coconut source)
    "ByteStringOutputException",  #837 (line in Coconut source)
    "byteStringOutput",  #838 (line in Coconut source)
    "createPipe",  #839 (line in Coconut source)
    "useHandleOpen",  #840 (line in Coconut source)
    "useHandleClose",  #841 (line in Coconut source)
    "ProcessConfig",  #842 (line in Coconut source)
    "proc",  #843 (line in Coconut source)
    "shell",  #844 (line in Coconut source)
    "setStdin",  #845 (line in Coconut source)
    "setStdout",  #846 (line in Coconut source)
    "setStderr",  #847 (line in Coconut source)
    "setWorkingDir",  #848 (line in Coconut source)
    "setWorkingDirInherit",  #849 (line in Coconut source)
    "setEnv",  #850 (line in Coconut source)
    "setEnvInherit",  #851 (line in Coconut source)
    "setCloseFds",  #852 (line in Coconut source)
    "setCreateGroup",  #853 (line in Coconut source)
    "setNewSession",  #854 (line in Coconut source)
    "setChildGroup",  #855 (line in Coconut source)
    "setChildGroupInherit",  #856 (line in Coconut source)
    "setChildUser",  #857 (line in Coconut source)
    "setChildUserInherit",  #858 (line in Coconut source)
    "Process",  #859 (line in Coconut source)
    "unsafeProcessHandle",  #860 (line in Coconut source)
    "getStdin",  #861 (line in Coconut source)
    "getStdout",  #862 (line in Coconut source)
    "getStderr",  #863 (line in Coconut source)
    "getPid",  #864 (line in Coconut source)
    "startProcess",  #865 (line in Coconut source)
    "stopProcess",  #866 (line in Coconut source)
    "withProcessTerm",  #867 (line in Coconut source)
    "withProcessWait",  #868 (line in Coconut source)
    "withProcessTerm_",  #869 (line in Coconut source)
    "withProcessWait_",  #870 (line in Coconut source)
    "ExitCodeException",  #871 (line in Coconut source)
    "exitCodeExceptionNoOutput",  #872 (line in Coconut source)
    "exitCodeExceptionWithOutput",  #873 (line in Coconut source)
    "waitExitCodeSTM",  #874 (line in Coconut source)
    "waitExitCode",  #875 (line in Coconut source)
    "getExitCodeSTM",  #876 (line in Coconut source)
    "getExitCode",  #877 (line in Coconut source)
    "checkExitCodeSTM",  #878 (line in Coconut source)
    "checkExitCode",  #879 (line in Coconut source)
    "runProcess",  #880 (line in Coconut source)
    "runProcess_",  #881 (line in Coconut source)
    "readProcess",  #882 (line in Coconut source)
    "readProcessStdout",  #883 (line in Coconut source)
    "readProcessStdout_",  #884 (line in Coconut source)
    "readProcessStderr",  #885 (line in Coconut source)
    "readProcessStderr_",  #886 (line in Coconut source)
    "readProcessInterleaved",  #887 (line in Coconut source)
    "readProcessInterleaved_"]  #888 (line in Coconut source)
