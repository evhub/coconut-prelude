#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xfc1316c8

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/System/Process/Typed.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
System.Process.Typed (the typed-process package): running other programs,
with what's connected to their input and output in their configuration's type:

    # a config is made by setting things one after another
    out, err = unIO(proc("sort", ["-r"]) |> setStdin$(byteStringInput(b"a\\nb\\n")) |> readProcess_)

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
from prelude.base.windows import is_closed  #34 (line in Coconut source)
from prelude.base.show import show  #35 (line in Coconut source)
from prelude.base.types import Either  #36 (line in Coconut source)
from prelude.base.types import Just  #36 (line in Coconut source)
from prelude.base.types import Left  #36 (line in Coconut source)
from prelude.base.types import Maybe  #36 (line in Coconut source)
from prelude.base.types import Right  #36 (line in Coconut source)
from prelude.base.types import Unit  #36 (line in Coconut source)
from prelude.base.types import either  #36 (line in Coconut source)
from prelude.base.types import nothing  #36 (line in Coconut source)
from prelude.Control.Concurrent import forkIO  #37 (line in Coconut source)
from prelude.Control.Concurrent.STM.TMVar import TMVar  #38 (line in Coconut source)
from prelude.Control.Concurrent.STM.TMVar import newEmptyTMVarIO  #38 (line in Coconut source)
from prelude.Control.Concurrent.STM.TMVar import putTMVar  #38 (line in Coconut source)
from prelude.Control.Concurrent.STM.TMVar import readTMVar  #38 (line in Coconut source)
from prelude.Control.Concurrent.STM.TMVar import tryReadTMVar  #38 (line in Coconut source)
from prelude.Control.Exception import bracket  #45 (line in Coconut source)
from prelude.Control.Exception import finally_  #45 (line in Coconut source)
from prelude.Control.Exception import mask_  #45 (line in Coconut source)
from prelude.Control.Exception import onException  #45 (line in Coconut source)
from prelude.Control.Monad import foldM  #46 (line in Coconut source)
from prelude.Control.Monad.STM import STM  #47 (line in Coconut source)
from prelude.Control.Monad.STM import atomically  #47 (line in Coconut source)
from prelude.Control.Monad.STM import throwSTM  #47 (line in Coconut source)
from prelude.System.Exit import ExitCode  #48 (line in Coconut source)
from prelude.System.Exit import ExitFailure  #48 (line in Coconut source)
from prelude.System.Exit import ExitSuccess  #48 (line in Coconut source)
from prelude.System.Process import CreatePipe  #49 (line in Coconut source)
from prelude.System.Process import CreateProcess  #49 (line in Coconut source)
from prelude.System.Process import Inherit  #49 (line in Coconut source)
from prelude.System.Process import NoStream  #49 (line in Coconut source)
from prelude.System.Process import ProcessHandle  #49 (line in Coconut source)
from prelude.System.Process import ShellCommand  #49 (line in Coconut source)
from prelude.System.Process import StdStream  #49 (line in Coconut source)
from prelude.System.Process import UseHandle  #49 (line in Coconut source)
from prelude.System.Process import createProcess  #49 (line in Coconut source)
from prelude.System.Process import terminateProcess  #49 (line in Coconut source)
from prelude.System.Process import waitForProcess  #49 (line in Coconut source)
import prelude.System.Process as _P  #62 (line in Coconut source)


if TYPE_CHECKING:  #65 (line in Coconut source)
    Handle = _coconut.TypeAliasType("Handle", 'T.Any')  # type: _coconut.typing.TypeAlias  #65 (line in Coconut source)
else:  #65 (line in Coconut source)
    Handle = _coconut_type_alias('Handle', 'T.Any', _coconut.globals())  #65 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #67 (line in Coconut source)
if TYPE_CHECKING:  #67 (line in Coconut source)
    _Created = _coconut.TypeAliasType("_Created", 'IO[(_coconut.typing.Tuple[_coconut_typevar_A_0, IO[T.Any]])]', type_params=(_coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  #67 (line in Coconut source)
else:  #67 (line in Coconut source)
    _Created = _coconut_type_alias('_Created', 'IO[(_coconut.typing.Tuple[_coconut_typevar_A_0, IO[T.Any]])]', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #67 (line in Coconut source)



_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #70 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #81 (line in Coconut source)
if TYPE_CHECKING:  #70 (line in Coconut source)
    class _coconut_data_fields_StreamSpec(_coconut.typing.Tuple['StdStream', '_coconut.typing.Callable[[T.Any, Maybe[Handle]], _Created[_coconut_typevar_A_1]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #70 (line in Coconut source)
        __match_args__ = ('ssStream', 'ssCreate')  #70 (line in Coconut source)
        def __new__(cls,  #70 (line in Coconut source)
            ssStream: 'StdStream',  #71 (line in Coconut source)
            ssCreate: '_coconut.typing.Callable[[T.Any, Maybe[Handle]], _Created[_coconut_typevar_A_1]]'):  #72 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #70 (line in Coconut source)
        @_coconut.property  #70 (line in Coconut source)
        def ssStream(self) -> 'StdStream':  #70 (line in Coconut source)
            raise _coconut.NotImplementedError()  #70 (line in Coconut source)
        @_coconut.property  #70 (line in Coconut source)
        def ssCreate(self) -> '_coconut.typing.Callable[[T.Any, Maybe[Handle]], _Created[_coconut_typevar_A_1]]':  #70 (line in Coconut source)
            raise _coconut.NotImplementedError()  #70 (line in Coconut source)
else:  #70 (line in Coconut source)
    class _coconut_data_fields_StreamSpec(_coconut.NamedTuple("StreamSpec", [("ssStream", 'StdStream'), ("ssCreate", '_coconut.typing.Callable[[T.Any, Maybe[Handle]], _Created[_coconut_typevar_A_1]]')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #70 (line in Coconut source)
        __slots__ = ()  #70 (line in Coconut source)
class StreamSpec(_coconut_data_fields_StreamSpec[_coconut_typevar_A_1], _coconut.typing.Generic[_coconut_typevar_A_1]):  #70 (line in Coconut source)
    """
    data StreamSpec (streamType :: StreamType) a
    -- how to connect one of a process's streams, and what that gives:
    --  ssCreate gets the config and any pipe, and returns that and what to do
    --  when the process is done with
    """  #79 (line in Coconut source)

    __slots__ = ()  #70 (line in Coconut source)
    _coconut_is_data = True  #70 (line in Coconut source)
    __match_args__ = ('ssStream', 'ssCreate')  #70 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #70 (line in Coconut source)
    def __eq__(self, other):  #70 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #70 (line in Coconut source)
    def __hash__(self):  #70 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #70 (line in Coconut source)
    if not TYPE_CHECKING:  #70 (line in Coconut source)
        ssStream: StdStream  #70 (line in Coconut source)
        ssCreate: _coconut.typing.Callable[[T.Any, Maybe[Handle]], _Created[_coconut_typevar_A_1]]  #70 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #70 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #70 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #70 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #70 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #70 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ssStream, ssCreate,) = _coconut.data_field_getters(2)  #70 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #70 (line in Coconut source)

    def __fmap__(self,  #81 (line in Coconut source)
            func: _coconut.typing.Callable[[_coconut_typevar_A_1], _coconut_typevar_B_0]) -> StreamSpec[_coconut_typevar_B_0]:  #84 (line in Coconut source)
        def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #81 (line in Coconut source)
            if TYPE_CHECKING:  #81 (line in Coconut source)
                h = pc = _coconut.typing.cast(_coconut.typing.Any, None)  #83 (line in Coconut source)
            else:  #81 (line in Coconut source)
                try: h = _coconut_lambda_locals_0['h'] if 'h' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #81 (line in Coconut source)
                except _coconut.NameError: pass  #81 (line in Coconut source)
                try: pc = _coconut_lambda_locals_0['pc'] if 'pc' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[1]()  #81 (line in Coconut source)
                except _coconut.NameError: pass  #81 (line in Coconut source)
            if TYPE_CHECKING:  #81 (line in Coconut source)
                _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([((func(x), cleanup)) for [x, cleanup] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #84 (line in Coconut source)
            else:  #81 (line in Coconut source)
                @_coconut_match_params('1 _coconut_match_arg_0')  #81 (line in Coconut source)
                def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #81 (line in Coconut source)
                    if TYPE_CHECKING:  #81 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut.unmatched  #81 (line in Coconut source)
                        _coconut_match_set_name_cleanup = _coconut.unmatched  #81 (line in Coconut source)
                        x = _coconut.unmatched  #84 (line in Coconut source)
                        cleanup = _coconut.unmatched  #84 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #81 (line in Coconut source)
                    if not TYPE_CHECKING and (_coconut_match_first_arg is not _coconut_sentinel):  #81 (line in Coconut source)
                        _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #81 (line in Coconut source)
                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #81 (line in Coconut source)
                    if not (_coconut_match_args_len == 1):  #81 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((x, cleanup))', _coconut_match_args, _coconut_match_kwargs)  #81 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #81 (line in Coconut source)
                    if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #81 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((x, cleanup))', _coconut_match_args, _coconut_match_kwargs)  #81 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_0[0]  #81 (line in Coconut source)
                    _coconut_match_set_name_cleanup = _coconut_match_temp_0[1]  #81 (line in Coconut source)
                    if _coconut_match_kwargs:  #81 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((x, cleanup))', _coconut_match_args, _coconut_match_kwargs)  #81 (line in Coconut source)
                    x = _coconut_match_set_name_x  #81 (line in Coconut source)
                    cleanup = _coconut_match_set_name_cleanup  #81 (line in Coconut source)
                    if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #81 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, cleanup))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #81 (line in Coconut source)
                    return (func(x), cleanup)  #84 (line in Coconut source)

            return _coconut_lambda_0  #81 (line in Coconut source)
        return StreamSpec(  #81 (line in Coconut source)
            self.ssStream,  #82 (line in Coconut source)
            lambda pc, h: self.ssCreate(pc, h).__fmap__(  #83 (line in Coconut source)
                ((lambda _coconut_lambda_arg_0: ([((func(x), cleanup)) for [x, cleanup] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or  #84 (line in Coconut source)
            (lambda: (lambda: h, lambda: pc, ))))))  #83 (line in Coconut source)


    def __repr__(self) -> str:  #88 (line in Coconut source)
        return f"<StreamSpec {self.ssStream}>"  #88 (line in Coconut source)


    # Streams:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ssStream', 'ssCreate'))  #88 (line in Coconut source)

_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #94 (line in Coconut source)

def mkStreamSpec(  #94 (line in Coconut source)
    stream: StdStream,  #95 (line in Coconut source)
    create: _coconut.typing.Callable[[T.Any, Maybe[Handle]], _Created[_coconut_typevar_A_2]]  #96 (line in Coconut source)
    ) -> StreamSpec[_coconut_typevar_A_2]:  #97 (line in Coconut source)
    """
    mkStreamSpec :: StdStream -> (ProcessConfig () () () -> Maybe Handle -> IO (a, IO ())) -> StreamSpec streamType a
    """  #100 (line in Coconut source)
    return StreamSpec(stream, create)  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkStreamSpec)  #94 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #104 (line in Coconut source)

def mkPipeStreamSpec(create: _coconut.typing.Callable[[T.Any, Handle], _Created[_coconut_typevar_A_3]]) -> StreamSpec[_coconut_typevar_A_3]:  #104 (line in Coconut source)
    """
    mkPipeStreamSpec :: (ProcessConfig () () () -> Handle -> IO (a, IO ())) -> StreamSpec streamType a
    """  #107 (line in Coconut source)
    return StreamSpec(CreatePipe(), lambda pc, h: create(pc, h.x))  # type: ignore  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkPipeStreamSpec)  #104 (line in Coconut source)


def _plain(stream: StdStream, cleanup: IO[T.Any]=pure(())) -> StreamSpec[Unit]:  # type: ignore  #111 (line in Coconut source)
    return StreamSpec(stream, lambda _, _h: IO.__pure__(((), cleanup)))  #112 (line in Coconut source)


#: inherit :: StreamSpec anyStreamType ()
#: -- the stream of this process (the default)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_plain)  # type: ignore  #111 (line in Coconut source)


inherit: StreamSpec[Unit] = _plain(Inherit())  #117 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #117 (line in Coconut source)

#: nullStream :: StreamSpec anyStreamType ()
#: -- nothing to read, or thrown away
nullStream: StreamSpec[Unit] = _plain(NoStream())  #121 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #121 (line in Coconut source)

#: closed :: StreamSpec anyStreamType ()
#: -- (the same as nullStream here, since Python can't start a process without
#: --  the stream)
closed: StreamSpec[Unit] = nullStream  #126 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #126 (line in Coconut source)


@_coconut_tco  #129 (line in Coconut source)
def byteStringInput(bs: bytes) -> StreamSpec[Unit]:  #129 (line in Coconut source)
    """
    byteStringInput :: ByteString -> StreamSpec 'STInput ()
    -- writes bs to the process's input, in another thread
    """  #133 (line in Coconut source)
    return _coconut_tail_call_of(mkPipeStreamSpec)(  #134 (line in Coconut source)
        lambda _, h: (seqM)(forkIO(IO(lambda: _write_all(h, bs))), IO.__pure__(  #135 (line in Coconut source)
            ((), IO.__pure__(())))))  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(byteStringInput)  #129 (line in Coconut source)


def _write_all(h: Handle, bs: bytes) -> None:  #141 (line in Coconut source)
    # (a process doesn't have to read all of its input)
    try:  #143 (line in Coconut source)
        h.buffer.write(bs)  #144 (line in Coconut source)
    except OSError as err:  #145 (line in Coconut source)
        if not is_closed(err):  #146 (line in Coconut source)
            raise  #147 (line in Coconut source)
    finally:  #148 (line in Coconut source)
        _close(h)  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_write_all)  #141 (line in Coconut source)


def _close(h: Handle) -> Unit:  #152 (line in Coconut source)
    try:  #153 (line in Coconut source)
        h.close()  #154 (line in Coconut source)
    except OSError as err:  #155 (line in Coconut source)
        if not is_closed(err):  #156 (line in Coconut source)
            raise  #157 (line in Coconut source)
    return ()  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_close)  #152 (line in Coconut source)


class ByteStringOutputException(Exception):  #161 (line in Coconut source)
    """
    data ByteStringOutputException = ByteStringOutputException SomeException (ProcessConfig () () ())
    -- reading a process's output failed
    """  #165 (line in Coconut source)


@_coconut_tco  #168 (line in Coconut source)
def _read_output(pc: T.Any, h: Handle) -> _Created[STM[bytes]]:  #168 (line in Coconut source)
    return _coconut_tail_call_of((bind))(newEmptyTMVarIO, (lambda var:  #169 (line in Coconut source)
        ((seqM)(  #174 (line in Coconut source)
        forkIO(  #170 (line in Coconut source)
            (bind)(  #172 (line in Coconut source)
            IO(lambda: _read_all(pc, h)),  #171 (line in Coconut source)
            (lambda result: atomically(putTMVar(var, result))))),  #172 (line in Coconut source)
        IO.__pure__(  #174 (line in Coconut source)
            ((bind)(readTMVar(var), _coconut_partial(either, throwSTM, STM.__pure__)), IO.__pure__(())))))))  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_output)  #168 (line in Coconut source)


@_coconut_tco  #180 (line in Coconut source)
def _read_all(pc: T.Any, h: Handle) -> Either[Exception, bytes]:  #180 (line in Coconut source)
    try:  #181 (line in Coconut source)
        with h:  #182 (line in Coconut source)
            return Right(h.buffer.read())  #183 (line in Coconut source)
    except Exception as exc:  #184 (line in Coconut source)
        return _coconut_tail_call_of(Left)(ByteStringOutputException(exc, pc))  #185 (line in Coconut source)


#: byteStringOutput :: StreamSpec 'STOutput (STM ByteString)
#: -- reads all of the output, in another thread, for a transaction that waits
#: --  for the end of it
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_all)  #180 (line in Coconut source)


byteStringOutput: StreamSpec[STM[bytes]] = mkPipeStreamSpec(_read_output)  #191 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #191 (line in Coconut source)

#: createPipe :: StreamSpec anyStreamType Handle
#: -- a Handle to write the input to or read the output from
createPipe: StreamSpec[Handle] = mkPipeStreamSpec(  #195 (line in Coconut source)
    lambda _, h: IO.__pure__((h, IO(lambda: _close(h)))))  #196 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #195 (line in Coconut source)


@_coconut_tco  #200 (line in Coconut source)
def useHandleOpen(h: Handle) -> StreamSpec[Unit]:  #200 (line in Coconut source)
    """
    useHandleOpen :: Handle -> StreamSpec anyStreamType ()
    """  #203 (line in Coconut source)
    return _coconut_tail_call_of(_plain)(UseHandle(h))  #204 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(useHandleOpen)  #200 (line in Coconut source)


@_coconut_tco  #207 (line in Coconut source)
def useHandleClose(h: Handle) -> StreamSpec[Unit]:  #207 (line in Coconut source)
    """
    useHandleClose :: Handle -> StreamSpec anyStreamType ()
    -- closes h when the process is done with
    """  #211 (line in Coconut source)
    return _coconut_tail_call_of(_plain)(UseHandle(h), IO(lambda: _close(h)))  #212 (line in Coconut source)


# Configuration:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(useHandleClose)  #207 (line in Coconut source)


_coconut_typevar_I_0 = _coconut.typing.TypeVar("_coconut_typevar_I_0", infer_variance=True)  #218 (line in Coconut source)
_coconut_typevar_O_0 = _coconut.typing.TypeVar("_coconut_typevar_O_0", infer_variance=True)  #218 (line in Coconut source)
_coconut_typevar_E_0 = _coconut.typing.TypeVar("_coconut_typevar_E_0", infer_variance=True)  #218 (line in Coconut source)
if TYPE_CHECKING:  #218 (line in Coconut source)
    class _coconut_data_fields_ProcessConfig(_coconut.typing.Tuple['CreateProcess', 'StreamSpec[_coconut_typevar_I_0]', 'StreamSpec[_coconut_typevar_O_0]', 'StreamSpec[_coconut_typevar_E_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_E_0]):  #218 (line in Coconut source)
        __match_args__ = ('pcProcess', 'pcStdin', 'pcStdout', 'pcStderr')  #218 (line in Coconut source)
        def __new__(cls,  #218 (line in Coconut source)
            pcProcess: 'CreateProcess',  #219 (line in Coconut source)
            pcStdin: 'StreamSpec[_coconut_typevar_I_0]',  #220 (line in Coconut source)
            pcStdout: 'StreamSpec[_coconut_typevar_O_0]',  #221 (line in Coconut source)
            pcStderr: 'StreamSpec[_coconut_typevar_E_0]'):  #222 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #218 (line in Coconut source)
        @_coconut.property  #218 (line in Coconut source)
        def pcProcess(self) -> 'CreateProcess':  #218 (line in Coconut source)
            raise _coconut.NotImplementedError()  #218 (line in Coconut source)
        @_coconut.property  #218 (line in Coconut source)
        def pcStdin(self) -> 'StreamSpec[_coconut_typevar_I_0]':  #218 (line in Coconut source)
            raise _coconut.NotImplementedError()  #218 (line in Coconut source)
        @_coconut.property  #218 (line in Coconut source)
        def pcStdout(self) -> 'StreamSpec[_coconut_typevar_O_0]':  #218 (line in Coconut source)
            raise _coconut.NotImplementedError()  #218 (line in Coconut source)
        @_coconut.property  #218 (line in Coconut source)
        def pcStderr(self) -> 'StreamSpec[_coconut_typevar_E_0]':  #218 (line in Coconut source)
            raise _coconut.NotImplementedError()  #218 (line in Coconut source)
else:  #218 (line in Coconut source)
    class _coconut_data_fields_ProcessConfig(_coconut.NamedTuple("ProcessConfig", [("pcProcess", 'CreateProcess'), ("pcStdin", 'StreamSpec[_coconut_typevar_I_0]'), ("pcStdout", 'StreamSpec[_coconut_typevar_O_0]'), ("pcStderr", 'StreamSpec[_coconut_typevar_E_0]')]), _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_E_0]):  #218 (line in Coconut source)
        __slots__ = ()  #218 (line in Coconut source)
class ProcessConfig(_coconut_data_fields_ProcessConfig[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_E_0], _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_O_0, _coconut_typevar_E_0]):  #218 (line in Coconut source)
    """
    data ProcessConfig stdin stdout stderr
    -- what to run and how, where the parameters are what getStdin, getStdout,
    --  and getStderr give
    """  #228 (line in Coconut source)
    __slots__ = ()  #218 (line in Coconut source)
    _coconut_is_data = True  #218 (line in Coconut source)
    __match_args__ = ('pcProcess', 'pcStdin', 'pcStdout', 'pcStderr')  #218 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #218 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #218 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #218 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #218 (line in Coconut source)
    def __eq__(self, other):  #218 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #218 (line in Coconut source)
    def __hash__(self):  #218 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #218 (line in Coconut source)
    if not TYPE_CHECKING:  #218 (line in Coconut source)
        pcProcess: CreateProcess  #218 (line in Coconut source)
        pcStdin: StreamSpec[_coconut_typevar_I_0]  #218 (line in Coconut source)
        pcStdout: StreamSpec[_coconut_typevar_O_0]  #218 (line in Coconut source)
        pcStderr: StreamSpec[_coconut_typevar_E_0]  #218 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #218 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #218 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #218 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #218 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #218 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (pcProcess, pcStdin, pcStdout, pcStderr,) = _coconut.data_field_getters(4)  #218 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #218 (line in Coconut source)

    @_coconut_tco  #229 (line in Coconut source)
    def __repr__(self) -> str:  #229 (line in Coconut source)
        return _coconut_tail_call_of(_described)(self.pcProcess)  #229 (line in Coconut source)


    def __show__(self) -> str:  #231 (line in Coconut source)
        return repr(self)  #231 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('pcProcess', 'pcStdin', 'pcStdout', 'pcStderr'))  #231 (line in Coconut source)

def _described(cp: CreateProcess) -> str:  #234 (line in Coconut source)
    _coconut_where_command_0 = (  #236 (line in Coconut source)
        f"Shell command: {cp.cmdspec.command}"  #237 (line in Coconut source)
        if (isinstance)(cp.cmdspec, ShellCommand)  #238 (line in Coconut source)
        else "Raw command: " + " ".join(  #239 (line in Coconut source)
            map(_escaped, [cp.cmdspec.executable, *cp.cmdspec.args])))  #240 (line in Coconut source)
    _coconut_where_where__0 = [f"Run from: {cp.cwd.x}",] if (isinstance)(cp.cwd, Just) else []  #243 (line in Coconut source)
    _coconut_where_env_0 = (  #244 (line in Coconut source)
        ["Modified environment:", *(f"{k}={v}" for k, v in dict(cp.env.x).items())]  #245 (line in Coconut source)
        if (isinstance)(cp.env, Just)  #246 (line in Coconut source)
        else [])  #247 (line in Coconut source)


    return "\n".join([_coconut_where_command_0, *_coconut_where_where__0, *_coconut_where_env_0, ""])  #235 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_described)  #234 (line in Coconut source)


def _escaped(arg: str) -> str:  #251 (line in Coconut source)
    return (arg  #252 (line in Coconut source)
        if arg and not set(arg) & set(" \\\"'")  #253 (line in Coconut source)
        else '"' + arg.replace("\\", "\\\\").replace('"', '\\"') + '"')  #254 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_escaped)  #251 (line in Coconut source)


def proc(executable: str, args: _coconut.typing.Iterable[str]) -> ProcessConfig[Unit, Unit, Unit]:  #258 (line in Coconut source)
    """
    proc :: FilePath -> [String] -> ProcessConfig () () ()
    """  #261 (line in Coconut source)
    return ProcessConfig(_P.proc(executable, args), inherit, inherit, inherit)  #262 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(proc)  #258 (line in Coconut source)


def shell(command: str) -> ProcessConfig[Unit, Unit, Unit]:  #265 (line in Coconut source)
    """
    shell :: String -> ProcessConfig () () ()
    """  #268 (line in Coconut source)
    return ProcessConfig(_P.shell(command), inherit, inherit, inherit)  #269 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shell)  #265 (line in Coconut source)


if TYPE_CHECKING:  #272 (line in Coconut source)
    @_coconut_tco  #272 (line in Coconut source)
    def _config(pc: T.Any) -> ProcessConfig[T.Any, T.Any, T.Any]:  #272 (line in Coconut source)
        """The config that a str is, as in Haskell's IsString instance."""  #272 (line in Coconut source)

        _coconut_case_item_0 = pc  #275 (line in Coconut source)
        if _coconut.bool():  #275 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, str)  #275 (line in Coconut source)
            _coconut_case_pc_0 = _coconut_case_item_0  #275 (line in Coconut source)
            if " " in _coconut_case_pc_0:  #275 (line in Coconut source)
                return shell(_coconut_case_pc_0)  #275 (line in Coconut source)
        if _coconut.isinstance(pc, str):  #276 (line in Coconut source)
            _coconut_case_pc_1 = _coconut_sentinel  #276 (line in Coconut source)
            return proc(_coconut_case_pc_1, [])  #276 (line in Coconut source)
        return pc  #277 (line in Coconut source)


else:  #272 (line in Coconut source)
    @_coconut_tco  #272 (line in Coconut source)
    @_coconut_match_params('0 pc', {"pc": 'T.Any', "return": 'ProcessConfig[T.Any, T.Any, T.Any]'})  #272 (line in Coconut source)
    def _config(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #272 (line in Coconut source)
        """The config that a str is, as in Haskell's IsString instance."""  #272 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #272 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #272 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #272 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #272 (line in Coconut source)
        if not _coconut_match_check_0:  #275 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #275 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("pc" in _coconut_match_kwargs)):  #275 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("pc")  #275 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_1, str):  #275 (line in Coconut source)
                    _coconut_match_set_name_pc = _coconut_match_temp_1  #275 (line in Coconut source)
                    if not _coconut_match_kwargs:  #275 (line in Coconut source)
                        _coconut_match_check_0 = True  #275 (line in Coconut source)
            if _coconut_match_check_0:  #275 (line in Coconut source)
                pc = _coconut_match_set_name_pc  #275 (line in Coconut source)
                if " " in pc:  #275 (line in Coconut source)

                    return _coconut_tail_call_of(shell)(pc)  #275 (line in Coconut source)
                else:  #275 (line in Coconut source)
                    _coconut_match_check_0 = False  #275 (line in Coconut source)

        if not _coconut_match_check_0:  #276 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #276 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("pc" in _coconut_match_kwargs)):  #276 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("pc")  #276 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_2, str):  #276 (line in Coconut source)
                    _coconut_match_set_name_pc = _coconut_match_temp_2  #276 (line in Coconut source)
                    if not _coconut_match_kwargs:  #276 (line in Coconut source)
                        _coconut_match_check_0 = True  #276 (line in Coconut source)
            if _coconut_match_check_0:  #276 (line in Coconut source)
                pc = _coconut_match_set_name_pc  #276 (line in Coconut source)

                return _coconut_tail_call_of(proc)(pc, [])  #276 (line in Coconut source)

        if not _coconut_match_check_0:  #277 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #277 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("pc" in _coconut_match_kwargs)):  #277 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("pc")  #277 (line in Coconut source)
                _coconut_match_set_name_pc = _coconut_match_temp_3  #277 (line in Coconut source)
                if not _coconut_match_kwargs:  #277 (line in Coconut source)
                    _coconut_match_check_0 = True  #277 (line in Coconut source)
            if _coconut_match_check_0:  #277 (line in Coconut source)
                pc = _coconut_match_set_name_pc  #277 (line in Coconut source)

                return pc  #277 (line in Coconut source)



        if _coconut_match_check_0 is False:  #272 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _config', _coconut_match_args, _coconut_match_kwargs)  #272 (line in Coconut source)




if TYPE_CHECKING:  #280 (line in Coconut source)
    @_coconut_tco  #280 (line in Coconut source)
    def _input_spec(spec: T.Any) -> StreamSpec[T.Any]:  #280 (line in Coconut source)

        if _coconut.isinstance(spec, str):  #282 (line in Coconut source)
            _coconut_case_spec_0 = spec  #282 (line in Coconut source)
            return byteStringInput(_coconut_case_spec_0.encode())  #282 (line in Coconut source)
        if _coconut.isinstance(spec, bytes):  #283 (line in Coconut source)
            _coconut_case_spec_1 = spec  #283 (line in Coconut source)
            return byteStringInput(_coconut_case_spec_1)  #283 (line in Coconut source)
        return spec  #284 (line in Coconut source)


else:  #280 (line in Coconut source)
    @_coconut_tco  #280 (line in Coconut source)
    @_coconut_match_params('0 spec', {"spec": 'T.Any', "return": 'StreamSpec[T.Any]'})  #280 (line in Coconut source)
    def _input_spec(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #280 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #280 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #280 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #280 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #280 (line in Coconut source)
        if not _coconut_match_check_1:  #282 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #282 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("spec" in _coconut_match_kwargs)):  #282 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("spec")  #282 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_4, str):  #282 (line in Coconut source)
                    _coconut_match_set_name_spec = _coconut_match_temp_4  #282 (line in Coconut source)
                    if not _coconut_match_kwargs:  #282 (line in Coconut source)
                        _coconut_match_check_1 = True  #282 (line in Coconut source)
            if _coconut_match_check_1:  #282 (line in Coconut source)
                spec = _coconut_match_set_name_spec  #282 (line in Coconut source)

                return _coconut_tail_call_of(byteStringInput)(spec.encode())  #282 (line in Coconut source)

        if not _coconut_match_check_1:  #283 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #283 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("spec" in _coconut_match_kwargs)):  #283 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("spec")  #283 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_5, bytes):  #283 (line in Coconut source)
                    _coconut_match_set_name_spec = _coconut_match_temp_5  #283 (line in Coconut source)
                    if not _coconut_match_kwargs:  #283 (line in Coconut source)
                        _coconut_match_check_1 = True  #283 (line in Coconut source)
            if _coconut_match_check_1:  #283 (line in Coconut source)
                spec = _coconut_match_set_name_spec  #283 (line in Coconut source)

                return _coconut_tail_call_of(byteStringInput)(spec)  #283 (line in Coconut source)

        if not _coconut_match_check_1:  #284 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #284 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("spec" in _coconut_match_kwargs)):  #284 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("spec")  #284 (line in Coconut source)
                _coconut_match_set_name_spec = _coconut_match_temp_6  #284 (line in Coconut source)
                if not _coconut_match_kwargs:  #284 (line in Coconut source)
                    _coconut_match_check_1 = True  #284 (line in Coconut source)
            if _coconut_match_check_1:  #284 (line in Coconut source)
                spec = _coconut_match_set_name_spec  #284 (line in Coconut source)

                return spec  #284 (line in Coconut source)



        if _coconut_match_check_1 is False:  #280 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _input_spec', _coconut_match_args, _coconut_match_kwargs)  #280 (line in Coconut source)




_coconut_typevar_I_1 = _coconut.typing.TypeVar("_coconut_typevar_I_1", infer_variance=True)  #287 (line in Coconut source)
_coconut_typevar_O_1 = _coconut.typing.TypeVar("_coconut_typevar_O_1", infer_variance=True)  #287 (line in Coconut source)
_coconut_typevar_E_1 = _coconut.typing.TypeVar("_coconut_typevar_E_1", infer_variance=True)  #287 (line in Coconut source)

@_coconut_tco  #294 (line in Coconut source)
def setStdin(  #287 (line in Coconut source)
    spec: _coconut.typing.Union[StreamSpec[_coconut_typevar_I_1], str, bytes],  #288 (line in Coconut source)
    pc: _coconut.typing.Union[ProcessConfig[T.Any, _coconut_typevar_O_1, _coconut_typevar_E_1], str]  #289 (line in Coconut source)
    ) -> ProcessConfig[_coconut_typevar_I_1, _coconut_typevar_O_1, _coconut_typevar_E_1]:  #290 (line in Coconut source)
    """
    setStdin :: StreamSpec 'STInput stdin -> ProcessConfig stdin0 stdout stderr -> ProcessConfig stdin stdout stderr
    -- (text or bytes are a byteStringInput)
    """  #294 (line in Coconut source)
    return _coconut_tail_call_of(_config(pc)._replace)(pcStdin=_input_spec(spec))  #295 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setStdin)  #287 (line in Coconut source)


_coconut_typevar_I_2 = _coconut.typing.TypeVar("_coconut_typevar_I_2", infer_variance=True)  #298 (line in Coconut source)
_coconut_typevar_O_2 = _coconut.typing.TypeVar("_coconut_typevar_O_2", infer_variance=True)  #298 (line in Coconut source)
_coconut_typevar_E_2 = _coconut.typing.TypeVar("_coconut_typevar_E_2", infer_variance=True)  #298 (line in Coconut source)

@_coconut_tco  #304 (line in Coconut source)
def setStdout(  #298 (line in Coconut source)
    spec: StreamSpec[_coconut_typevar_O_2],  #299 (line in Coconut source)
    pc: _coconut.typing.Union[ProcessConfig[_coconut_typevar_I_2, T.Any, _coconut_typevar_E_2], str]  #300 (line in Coconut source)
    ) -> ProcessConfig[_coconut_typevar_I_2, _coconut_typevar_O_2, _coconut_typevar_E_2]:  #301 (line in Coconut source)
    """
    setStdout :: StreamSpec 'STOutput stdout -> ProcessConfig stdin stdout0 stderr -> ProcessConfig stdin stdout stderr
    """  #304 (line in Coconut source)
    return _coconut_tail_call_of(_config(pc)._replace)(pcStdout=spec)  #305 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setStdout)  #298 (line in Coconut source)


_coconut_typevar_I_3 = _coconut.typing.TypeVar("_coconut_typevar_I_3", infer_variance=True)  #308 (line in Coconut source)
_coconut_typevar_O_3 = _coconut.typing.TypeVar("_coconut_typevar_O_3", infer_variance=True)  #308 (line in Coconut source)
_coconut_typevar_E_3 = _coconut.typing.TypeVar("_coconut_typevar_E_3", infer_variance=True)  #308 (line in Coconut source)

@_coconut_tco  #314 (line in Coconut source)
def setStderr(  #308 (line in Coconut source)
    spec: StreamSpec[_coconut_typevar_E_3],  #309 (line in Coconut source)
    pc: _coconut.typing.Union[ProcessConfig[_coconut_typevar_I_3, _coconut_typevar_O_3, T.Any], str]  #310 (line in Coconut source)
    ) -> ProcessConfig[_coconut_typevar_I_3, _coconut_typevar_O_3, _coconut_typevar_E_3]:  #311 (line in Coconut source)
    """
    setStderr :: StreamSpec 'STOutput stderr -> ProcessConfig stdin stdout stderr0 -> ProcessConfig stdin stdout stderr
    """  #314 (line in Coconut source)
    return _coconut_tail_call_of(_config(pc)._replace)(pcStderr=spec)  #315 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setStderr)  #308 (line in Coconut source)


_coconut_typevar_I_4 = _coconut.typing.TypeVar("_coconut_typevar_I_4", infer_variance=True)  #318 (line in Coconut source)
_coconut_typevar_O_4 = _coconut.typing.TypeVar("_coconut_typevar_O_4", infer_variance=True)  #318 (line in Coconut source)
_coconut_typevar_E_4 = _coconut.typing.TypeVar("_coconut_typevar_E_4", infer_variance=True)  #318 (line in Coconut source)

@_coconut_tco  #322 (line in Coconut source)
def _set(  #318 (line in Coconut source)
    pc: _coconut.typing.Union[ProcessConfig[_coconut_typevar_I_4, _coconut_typevar_O_4, _coconut_typevar_E_4], str],  #319 (line in Coconut source)
    **fields: T.Any  #320 (line in Coconut source)
    ) -> ProcessConfig[_coconut_typevar_I_4, _coconut_typevar_O_4, _coconut_typevar_E_4]:  #321 (line in Coconut source)
    _coconut_where_config_0 = _config(pc)  #323 (line in Coconut source)


    return _coconut_tail_call_of(_coconut_where_config_0._replace)(pcProcess=_coconut_where_config_0.pcProcess._replace(**fields))  #322 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_set)  #318 (line in Coconut source)


_coconut_typevar_I_5 = _coconut.typing.TypeVar("_coconut_typevar_I_5", infer_variance=True)  #326 (line in Coconut source)
_coconut_typevar_O_5 = _coconut.typing.TypeVar("_coconut_typevar_O_5", infer_variance=True)  #326 (line in Coconut source)
_coconut_typevar_E_5 = _coconut.typing.TypeVar("_coconut_typevar_E_5", infer_variance=True)  #326 (line in Coconut source)

@_coconut_tco  #332 (line in Coconut source)
def setWorkingDir(  #326 (line in Coconut source)
    path: str,  #327 (line in Coconut source)
    pc: _coconut.typing.Union[ProcessConfig[_coconut_typevar_I_5, _coconut_typevar_O_5, _coconut_typevar_E_5], str]  #328 (line in Coconut source)
    ) -> ProcessConfig[_coconut_typevar_I_5, _coconut_typevar_O_5, _coconut_typevar_E_5]:  #329 (line in Coconut source)
    """
    setWorkingDir :: FilePath -> ProcessConfig stdin stdout stderr -> ProcessConfig stdin stdout stderr
    """  #332 (line in Coconut source)
    return _coconut_tail_call_of(_set)(pc, cwd=Just(path))  #333 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setWorkingDir)  #326 (line in Coconut source)


_coconut_typevar_I_6 = _coconut.typing.TypeVar("_coconut_typevar_I_6", infer_variance=True)  #336 (line in Coconut source)
_coconut_typevar_O_6 = _coconut.typing.TypeVar("_coconut_typevar_O_6", infer_variance=True)  #336 (line in Coconut source)
_coconut_typevar_E_6 = _coconut.typing.TypeVar("_coconut_typevar_E_6", infer_variance=True)  #336 (line in Coconut source)

@_coconut_tco  #339 (line in Coconut source)
def setWorkingDirInherit(pc: ProcessConfig[_coconut_typevar_I_6, _coconut_typevar_O_6, _coconut_typevar_E_6]) -> ProcessConfig[_coconut_typevar_I_6, _coconut_typevar_O_6, _coconut_typevar_E_6]:  #336 (line in Coconut source)
    """
    setWorkingDirInherit :: ProcessConfig stdin stdout stderr -> ProcessConfig stdin stdout stderr
    """  #339 (line in Coconut source)
    return _coconut_tail_call_of(_set)(pc, cwd=nothing)  #340 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setWorkingDirInherit)  #336 (line in Coconut source)


_coconut_typevar_I_7 = _coconut.typing.TypeVar("_coconut_typevar_I_7", infer_variance=True)  #343 (line in Coconut source)
_coconut_typevar_O_7 = _coconut.typing.TypeVar("_coconut_typevar_O_7", infer_variance=True)  #343 (line in Coconut source)
_coconut_typevar_E_7 = _coconut.typing.TypeVar("_coconut_typevar_E_7", infer_variance=True)  #343 (line in Coconut source)

@_coconut_tco  #350 (line in Coconut source)
def setEnv(  #343 (line in Coconut source)
    env: T.Any,  #344 (line in Coconut source)
    pc: _coconut.typing.Union[ProcessConfig[_coconut_typevar_I_7, _coconut_typevar_O_7, _coconut_typevar_E_7], str]  #345 (line in Coconut source)
    ) -> ProcessConfig[_coconut_typevar_I_7, _coconut_typevar_O_7, _coconut_typevar_E_7]:  #346 (line in Coconut source)
    """
    setEnv :: [(String, String)] -> ProcessConfig stdin stdout stderr -> ProcessConfig stdin stdout stderr
    -- all of the environment, as pairs or a dict
    """  #350 (line in Coconut source)
    return _coconut_tail_call_of(_set)(pc, env=Just(env))  #351 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setEnv)  #343 (line in Coconut source)


_coconut_typevar_I_8 = _coconut.typing.TypeVar("_coconut_typevar_I_8", infer_variance=True)  #354 (line in Coconut source)
_coconut_typevar_O_8 = _coconut.typing.TypeVar("_coconut_typevar_O_8", infer_variance=True)  #354 (line in Coconut source)
_coconut_typevar_E_8 = _coconut.typing.TypeVar("_coconut_typevar_E_8", infer_variance=True)  #354 (line in Coconut source)

@_coconut_tco  #357 (line in Coconut source)
def setEnvInherit(pc: ProcessConfig[_coconut_typevar_I_8, _coconut_typevar_O_8, _coconut_typevar_E_8]) -> ProcessConfig[_coconut_typevar_I_8, _coconut_typevar_O_8, _coconut_typevar_E_8]:  #354 (line in Coconut source)
    """
    setEnvInherit :: ProcessConfig stdin stdout stderr -> ProcessConfig stdin stdout stderr
    """  #357 (line in Coconut source)
    return _coconut_tail_call_of(_set)(pc, env=nothing)  #358 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setEnvInherit)  #354 (line in Coconut source)


_coconut_typevar_I_9 = _coconut.typing.TypeVar("_coconut_typevar_I_9", infer_variance=True)  #361 (line in Coconut source)
_coconut_typevar_O_9 = _coconut.typing.TypeVar("_coconut_typevar_O_9", infer_variance=True)  #361 (line in Coconut source)
_coconut_typevar_E_9 = _coconut.typing.TypeVar("_coconut_typevar_E_9", infer_variance=True)  #361 (line in Coconut source)

@_coconut_tco  #367 (line in Coconut source)
def setCloseFds(  #361 (line in Coconut source)
    x: bool,  #362 (line in Coconut source)
    pc: _coconut.typing.Union[ProcessConfig[_coconut_typevar_I_9, _coconut_typevar_O_9, _coconut_typevar_E_9], str]  #363 (line in Coconut source)
    ) -> ProcessConfig[_coconut_typevar_I_9, _coconut_typevar_O_9, _coconut_typevar_E_9]:  #364 (line in Coconut source)
    """
    setCloseFds :: Bool -> ProcessConfig stdin stdout stderr -> ProcessConfig stdin stdout stderr
    """  #367 (line in Coconut source)
    return _coconut_tail_call_of(_set)(pc, close_fds=x)  #368 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setCloseFds)  #361 (line in Coconut source)


_coconut_typevar_I_10 = _coconut.typing.TypeVar("_coconut_typevar_I_10", infer_variance=True)  #371 (line in Coconut source)
_coconut_typevar_O_10 = _coconut.typing.TypeVar("_coconut_typevar_O_10", infer_variance=True)  #371 (line in Coconut source)
_coconut_typevar_E_10 = _coconut.typing.TypeVar("_coconut_typevar_E_10", infer_variance=True)  #371 (line in Coconut source)

@_coconut_tco  #377 (line in Coconut source)
def setCreateGroup(  #371 (line in Coconut source)
    x: bool,  #372 (line in Coconut source)
    pc: _coconut.typing.Union[ProcessConfig[_coconut_typevar_I_10, _coconut_typevar_O_10, _coconut_typevar_E_10], str]  #373 (line in Coconut source)
    ) -> ProcessConfig[_coconut_typevar_I_10, _coconut_typevar_O_10, _coconut_typevar_E_10]:  #374 (line in Coconut source)
    """
    setCreateGroup :: Bool -> ProcessConfig stdin stdout stderr -> ProcessConfig stdin stdout stderr
    """  #377 (line in Coconut source)
    return _coconut_tail_call_of(_set)(pc, create_group=x)  #378 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setCreateGroup)  #371 (line in Coconut source)


_coconut_typevar_I_11 = _coconut.typing.TypeVar("_coconut_typevar_I_11", infer_variance=True)  #381 (line in Coconut source)
_coconut_typevar_O_11 = _coconut.typing.TypeVar("_coconut_typevar_O_11", infer_variance=True)  #381 (line in Coconut source)
_coconut_typevar_E_11 = _coconut.typing.TypeVar("_coconut_typevar_E_11", infer_variance=True)  #381 (line in Coconut source)

@_coconut_tco  #387 (line in Coconut source)
def setNewSession(  #381 (line in Coconut source)
    x: bool,  #382 (line in Coconut source)
    pc: _coconut.typing.Union[ProcessConfig[_coconut_typevar_I_11, _coconut_typevar_O_11, _coconut_typevar_E_11], str]  #383 (line in Coconut source)
    ) -> ProcessConfig[_coconut_typevar_I_11, _coconut_typevar_O_11, _coconut_typevar_E_11]:  #384 (line in Coconut source)
    """
    setNewSession :: Bool -> ProcessConfig stdin stdout stderr -> ProcessConfig stdin stdout stderr
    """  #387 (line in Coconut source)
    return _coconut_tail_call_of(_set)(pc, new_session=x)  #388 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setNewSession)  #381 (line in Coconut source)


_coconut_typevar_I_12 = _coconut.typing.TypeVar("_coconut_typevar_I_12", infer_variance=True)  #391 (line in Coconut source)
_coconut_typevar_O_12 = _coconut.typing.TypeVar("_coconut_typevar_O_12", infer_variance=True)  #391 (line in Coconut source)
_coconut_typevar_E_12 = _coconut.typing.TypeVar("_coconut_typevar_E_12", infer_variance=True)  #391 (line in Coconut source)

@_coconut_tco  #397 (line in Coconut source)
def setChildGroup(  #391 (line in Coconut source)
    group: int,  #392 (line in Coconut source)
    pc: _coconut.typing.Union[ProcessConfig[_coconut_typevar_I_12, _coconut_typevar_O_12, _coconut_typevar_E_12], str]  #393 (line in Coconut source)
    ) -> ProcessConfig[_coconut_typevar_I_12, _coconut_typevar_O_12, _coconut_typevar_E_12]:  #394 (line in Coconut source)
    """
    setChildGroup :: GroupID -> ProcessConfig stdin stdout stderr -> ProcessConfig stdin stdout stderr
    """  #397 (line in Coconut source)
    return _coconut_tail_call_of(_set)(pc, child_group=Just(group))  #398 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setChildGroup)  #391 (line in Coconut source)


_coconut_typevar_I_13 = _coconut.typing.TypeVar("_coconut_typevar_I_13", infer_variance=True)  #401 (line in Coconut source)
_coconut_typevar_O_13 = _coconut.typing.TypeVar("_coconut_typevar_O_13", infer_variance=True)  #401 (line in Coconut source)
_coconut_typevar_E_13 = _coconut.typing.TypeVar("_coconut_typevar_E_13", infer_variance=True)  #401 (line in Coconut source)

@_coconut_tco  #404 (line in Coconut source)
def setChildGroupInherit(pc: ProcessConfig[_coconut_typevar_I_13, _coconut_typevar_O_13, _coconut_typevar_E_13]) -> ProcessConfig[_coconut_typevar_I_13, _coconut_typevar_O_13, _coconut_typevar_E_13]:  #401 (line in Coconut source)
    """
    setChildGroupInherit :: ProcessConfig stdin stdout stderr -> ProcessConfig stdin stdout stderr
    """  #404 (line in Coconut source)
    return _coconut_tail_call_of(_set)(pc, child_group=nothing)  #405 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setChildGroupInherit)  #401 (line in Coconut source)


_coconut_typevar_I_14 = _coconut.typing.TypeVar("_coconut_typevar_I_14", infer_variance=True)  #408 (line in Coconut source)
_coconut_typevar_O_14 = _coconut.typing.TypeVar("_coconut_typevar_O_14", infer_variance=True)  #408 (line in Coconut source)
_coconut_typevar_E_14 = _coconut.typing.TypeVar("_coconut_typevar_E_14", infer_variance=True)  #408 (line in Coconut source)

@_coconut_tco  #414 (line in Coconut source)
def setChildUser(  #408 (line in Coconut source)
    user: int,  #409 (line in Coconut source)
    pc: _coconut.typing.Union[ProcessConfig[_coconut_typevar_I_14, _coconut_typevar_O_14, _coconut_typevar_E_14], str]  #410 (line in Coconut source)
    ) -> ProcessConfig[_coconut_typevar_I_14, _coconut_typevar_O_14, _coconut_typevar_E_14]:  #411 (line in Coconut source)
    """
    setChildUser :: UserID -> ProcessConfig stdin stdout stderr -> ProcessConfig stdin stdout stderr
    """  #414 (line in Coconut source)
    return _coconut_tail_call_of(_set)(pc, child_user=Just(user))  #415 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setChildUser)  #408 (line in Coconut source)


_coconut_typevar_I_15 = _coconut.typing.TypeVar("_coconut_typevar_I_15", infer_variance=True)  #418 (line in Coconut source)
_coconut_typevar_O_15 = _coconut.typing.TypeVar("_coconut_typevar_O_15", infer_variance=True)  #418 (line in Coconut source)
_coconut_typevar_E_15 = _coconut.typing.TypeVar("_coconut_typevar_E_15", infer_variance=True)  #418 (line in Coconut source)

@_coconut_tco  #421 (line in Coconut source)
def setChildUserInherit(pc: ProcessConfig[_coconut_typevar_I_15, _coconut_typevar_O_15, _coconut_typevar_E_15]) -> ProcessConfig[_coconut_typevar_I_15, _coconut_typevar_O_15, _coconut_typevar_E_15]:  #418 (line in Coconut source)
    """
    setChildUserInherit :: ProcessConfig stdin stdout stderr -> ProcessConfig stdin stdout stderr
    """  #421 (line in Coconut source)
    return _coconut_tail_call_of(_set)(pc, child_user=nothing)  #422 (line in Coconut source)


# Processes:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setChildUserInherit)  #418 (line in Coconut source)


_coconut_typevar_I_16 = _coconut.typing.TypeVar("_coconut_typevar_I_16", infer_variance=True)  #428 (line in Coconut source)
_coconut_typevar_O_16 = _coconut.typing.TypeVar("_coconut_typevar_O_16", infer_variance=True)  #428 (line in Coconut source)
_coconut_typevar_E_16 = _coconut.typing.TypeVar("_coconut_typevar_E_16", infer_variance=True)  #428 (line in Coconut source)
if TYPE_CHECKING:  #428 (line in Coconut source)
    class _coconut_data_fields_Process(_coconut.typing.Tuple['ProcessConfig[T.Any, T.Any, T.Any]', '_coconut_typevar_I_16', '_coconut_typevar_O_16', '_coconut_typevar_E_16', 'ProcessHandle', 'TMVar[ExitCode]', 'IO[T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_I_16, _coconut_typevar_O_16, _coconut_typevar_E_16]):  #428 (line in Coconut source)
        __match_args__ = ('processConfig', 'processStdin', 'processStdout', 'processStderr', 'unsafeProcessHandle', 'processExitCode', 'processCleanup')  #428 (line in Coconut source)
        def __new__(cls,  #428 (line in Coconut source)
            processConfig: 'ProcessConfig[T.Any, T.Any, T.Any]',  #429 (line in Coconut source)
            processStdin: '_coconut_typevar_I_16',  #430 (line in Coconut source)
            processStdout: '_coconut_typevar_O_16',  #431 (line in Coconut source)
            processStderr: '_coconut_typevar_E_16',  #432 (line in Coconut source)
            unsafeProcessHandle: 'ProcessHandle',  #433 (line in Coconut source)
            processExitCode: 'TMVar[ExitCode]',  #434 (line in Coconut source)
            processCleanup: 'IO[T.Any]'):  #435 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #428 (line in Coconut source)
        @_coconut.property  #428 (line in Coconut source)
        def processConfig(self) -> 'ProcessConfig[T.Any, T.Any, T.Any]':  #428 (line in Coconut source)
            raise _coconut.NotImplementedError()  #428 (line in Coconut source)
        @_coconut.property  #428 (line in Coconut source)
        def processStdin(self) -> '_coconut_typevar_I_16':  #428 (line in Coconut source)
            raise _coconut.NotImplementedError()  #428 (line in Coconut source)
        @_coconut.property  #428 (line in Coconut source)
        def processStdout(self) -> '_coconut_typevar_O_16':  #428 (line in Coconut source)
            raise _coconut.NotImplementedError()  #428 (line in Coconut source)
        @_coconut.property  #428 (line in Coconut source)
        def processStderr(self) -> '_coconut_typevar_E_16':  #428 (line in Coconut source)
            raise _coconut.NotImplementedError()  #428 (line in Coconut source)
        @_coconut.property  #428 (line in Coconut source)
        def unsafeProcessHandle(self) -> 'ProcessHandle':  #428 (line in Coconut source)
            raise _coconut.NotImplementedError()  #428 (line in Coconut source)
        @_coconut.property  #428 (line in Coconut source)
        def processExitCode(self) -> 'TMVar[ExitCode]':  #428 (line in Coconut source)
            raise _coconut.NotImplementedError()  #428 (line in Coconut source)
        @_coconut.property  #428 (line in Coconut source)
        def processCleanup(self) -> 'IO[T.Any]':  #428 (line in Coconut source)
            raise _coconut.NotImplementedError()  #428 (line in Coconut source)
else:  #428 (line in Coconut source)
    class _coconut_data_fields_Process(_coconut.NamedTuple("Process", [("processConfig", 'ProcessConfig[T.Any, T.Any, T.Any]'), ("processStdin", '_coconut_typevar_I_16'), ("processStdout", '_coconut_typevar_O_16'), ("processStderr", '_coconut_typevar_E_16'), ("unsafeProcessHandle", 'ProcessHandle'), ("processExitCode", 'TMVar[ExitCode]'), ("processCleanup", 'IO[T.Any]')]), _coconut.typing.Generic[_coconut_typevar_I_16, _coconut_typevar_O_16, _coconut_typevar_E_16]):  #428 (line in Coconut source)
        __slots__ = ()  #428 (line in Coconut source)
class Process(_coconut_data_fields_Process[_coconut_typevar_I_16, _coconut_typevar_O_16, _coconut_typevar_E_16], _coconut.typing.Generic[_coconut_typevar_I_16, _coconut_typevar_O_16, _coconut_typevar_E_16]):  #428 (line in Coconut source)
    """
    data Process stdin stdout stderr
    -- a process that's been started
    """  #440 (line in Coconut source)
    __slots__ = ()  #428 (line in Coconut source)
    _coconut_is_data = True  #428 (line in Coconut source)
    __match_args__ = ('processConfig', 'processStdin', 'processStdout', 'processStderr', 'unsafeProcessHandle', 'processExitCode', 'processCleanup')  #428 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #428 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #428 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #428 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #428 (line in Coconut source)
    def __eq__(self, other):  #428 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #428 (line in Coconut source)
    def __hash__(self):  #428 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #428 (line in Coconut source)
    if not TYPE_CHECKING:  #428 (line in Coconut source)
        processConfig: ProcessConfig[T.Any, T.Any, T.Any]  #428 (line in Coconut source)
        processStdin: _coconut_typevar_I_16  #428 (line in Coconut source)
        processStdout: _coconut_typevar_O_16  #428 (line in Coconut source)
        processStderr: _coconut_typevar_E_16  #428 (line in Coconut source)
        unsafeProcessHandle: ProcessHandle  #428 (line in Coconut source)
        processExitCode: TMVar[ExitCode]  #428 (line in Coconut source)
        processCleanup: IO[T.Any]  #428 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #428 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #428 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #428 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #428 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #428 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (processConfig, processStdin, processStdout, processStderr, unsafeProcessHandle, processExitCode, processCleanup,) = _coconut.data_field_getters(7)  #428 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #428 (line in Coconut source)

    def __repr__(self) -> str:  #441 (line in Coconut source)
        return f"<Process {self.unsafeProcessHandle.popen.pid}>"  #441 (line in Coconut source)


    #: unsafeProcessHandle :: Process stdin stdout stderr -> ProcessHandle

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('processConfig', 'processStdin', 'processStdout', 'processStderr', 'unsafeProcessHandle', 'processExitCode', 'processCleanup'))  #441 (line in Coconut source)

unsafeProcessHandle = ((lambda _coconut_obj: _coconut_obj.unsafeProcessHandle) if TYPE_CHECKING else _coconut.operator.attrgetter("unsafeProcessHandle"))  #445 (line in Coconut source)


_coconut_typevar_I_17 = _coconut.typing.TypeVar("_coconut_typevar_I_17", infer_variance=True)  #448 (line in Coconut source)

def getStdin(p: Process[_coconut_typevar_I_17, T.Any, T.Any]) -> _coconut_typevar_I_17:  #448 (line in Coconut source)
    """
    getStdin :: Process stdin stdout stderr -> stdin
    """  #451 (line in Coconut source)
    return p.processStdin  #452 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getStdin)  #448 (line in Coconut source)


_coconut_typevar_O_17 = _coconut.typing.TypeVar("_coconut_typevar_O_17", infer_variance=True)  #455 (line in Coconut source)

def getStdout(p: Process[T.Any, _coconut_typevar_O_17, T.Any]) -> _coconut_typevar_O_17:  #455 (line in Coconut source)
    """
    getStdout :: Process stdin stdout stderr -> stdout
    """  #458 (line in Coconut source)
    return p.processStdout  #459 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getStdout)  #455 (line in Coconut source)


_coconut_typevar_E_17 = _coconut.typing.TypeVar("_coconut_typevar_E_17", infer_variance=True)  #462 (line in Coconut source)

def getStderr(p: Process[T.Any, T.Any, _coconut_typevar_E_17]) -> _coconut_typevar_E_17:  #462 (line in Coconut source)
    """
    getStderr :: Process stdin stdout stderr -> stderr
    """  #465 (line in Coconut source)
    return p.processStderr  #466 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getStderr)  #462 (line in Coconut source)


@_coconut_tco  #469 (line in Coconut source)
def getPid(p: Process[T.Any, T.Any, T.Any]) -> IO[Maybe[int]]:  #469 (line in Coconut source)
    """
    getPid :: Process stdin stdout stderr -> IO (Maybe Pid)
    """  #472 (line in Coconut source)
    return _coconut_tail_call_of(_P.getPid)(p.unsafeProcessHandle)  #473 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getPid)  #469 (line in Coconut source)


_coconut_typevar_I_18 = _coconut.typing.TypeVar("_coconut_typevar_I_18", infer_variance=True)  #476 (line in Coconut source)
_coconut_typevar_O_18 = _coconut.typing.TypeVar("_coconut_typevar_O_18", infer_variance=True)  #476 (line in Coconut source)
_coconut_typevar_E_18 = _coconut.typing.TypeVar("_coconut_typevar_E_18", infer_variance=True)  #476 (line in Coconut source)

@_coconut_tco  #481 (line in Coconut source)
def startProcess(pc: _coconut.typing.Union[ProcessConfig[_coconut_typevar_I_18, _coconut_typevar_O_18, _coconut_typevar_E_18], str]) -> IO[Process[_coconut_typevar_I_18, _coconut_typevar_O_18, _coconut_typevar_E_18]]:  #476 (line in Coconut source)
    """
    startProcess :: MonadIO m => ProcessConfig stdin stdout stderr -> m (Process stdin stdout stderr)
    -- stopProcess has to be called on it at some point; withProcessWait and
    --  withProcessTerm do that by themselves
    """  #481 (line in Coconut source)
    _coconut_where_config_1 = _config(pc)  #487 (line in Coconut source)


    @_coconut_tco  #482 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #482 (line in Coconut source)
    def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #482 (line in Coconut source)
        if TYPE_CHECKING:  #482 (line in Coconut source)
            _coconut_match_set_name_h_in = _coconut.unmatched  #482 (line in Coconut source)
            _coconut_match_set_name_h_out = _coconut.unmatched  #482 (line in Coconut source)
            _coconut_match_set_name_h_err = _coconut.unmatched  #482 (line in Coconut source)
            _coconut_match_set_name_ph = _coconut.unmatched  #482 (line in Coconut source)
            h_in = _coconut.unmatched  #486 (line in Coconut source)
            h_out = _coconut.unmatched  #486 (line in Coconut source)
            h_err = _coconut.unmatched  #486 (line in Coconut source)
            ph = _coconut.unmatched  #486 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #482 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #482 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #482 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((h_in, h_out, h_err, ph))', _coconut_match_args, _coconut_match_kwargs)  #482 (line in Coconut source)
        _coconut_match_temp_7 = _coconut_match_args[0]  #482 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_7, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_7) == 4)):  #482 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((h_in, h_out, h_err, ph))', _coconut_match_args, _coconut_match_kwargs)  #482 (line in Coconut source)
        _coconut_match_set_name_h_in = _coconut_match_temp_7[0]  #482 (line in Coconut source)
        _coconut_match_set_name_h_out = _coconut_match_temp_7[1]  #482 (line in Coconut source)
        _coconut_match_set_name_h_err = _coconut_match_temp_7[2]  #482 (line in Coconut source)
        _coconut_match_set_name_ph = _coconut_match_temp_7[3]  #482 (line in Coconut source)
        if _coconut_match_kwargs:  #482 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((h_in, h_out, h_err, ph))', _coconut_match_args, _coconut_match_kwargs)  #482 (line in Coconut source)
        h_in = _coconut_match_set_name_h_in  #482 (line in Coconut source)
        h_out = _coconut_match_set_name_h_out  #482 (line in Coconut source)
        h_err = _coconut_match_set_name_h_err  #482 (line in Coconut source)
        ph = _coconut_match_set_name_ph  #482 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)):  #482 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((h_in, h_out, h_err, ph))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #482 (line in Coconut source)
        return _coconut_tail_call_of(_set_up)(_coconut_where_config_1, (h_in, h_out, h_err), ph)  #486 (line in Coconut source)

    return _coconut_tail_call_of(mask_)(  #482 (line in Coconut source)
        (bind)  #486 (line in Coconut source)
        (createProcess(_coconut_where_config_1.pcProcess._replace(  #482 (line in Coconut source)
        std_in=_coconut_where_config_1.pcStdin.ssStream,  #483 (line in Coconut source)
        std_out=_coconut_where_config_1.pcStdout.ssStream,  #484 (line in Coconut source)
        std_err=_coconut_where_config_1.pcStderr.ssStream)), (_coconut_lambda_1)))  #485 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(startProcess)  #476 (line in Coconut source)


@_coconut_tco  #490 (line in Coconut source)
def _set_up(  #490 (line in Coconut source)
    config: ProcessConfig[T.Any, T.Any, T.Any],  #491 (line in Coconut source)
    pipes: T.Any,  #492 (line in Coconut source)
    ph: ProcessHandle  #493 (line in Coconut source)
    ) -> IO[Process[T.Any, T.Any, T.Any]]:  #494 (line in Coconut source)
    def _coconut_lambda_builder_1(_coconut_lambda_locals_1, _coconut_lambda_refs_1):  #495 (line in Coconut source)
        if TYPE_CHECKING:  #495 (line in Coconut source)
            code = _coconut.typing.cast(_coconut.typing.Any, None)  #495 (line in Coconut source)
        else:  #495 (line in Coconut source)
            try: code = _coconut_lambda_locals_1['code'] if 'code' in _coconut_lambda_locals_1 else _coconut_lambda_refs_1()[0]()  #495 (line in Coconut source)
            except _coconut.NameError: pass  #495 (line in Coconut source)
        if TYPE_CHECKING:  #495 (line in Coconut source)
            _coconut_lambda_2 = (lambda _coconut_lambda_arg_0: ([(Process(  #504 (line in Coconut source)
                        config, streams[0], streams[1], streams[2], ph, code, cleanup)) for  #505 (line in Coconut source)
                    [streams, cleanup] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #504 (line in Coconut source)
        else:  #495 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #495 (line in Coconut source)
            def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #495 (line in Coconut source)
                if TYPE_CHECKING:  #495 (line in Coconut source)
                    _coconut_match_set_name_streams = _coconut.unmatched  #495 (line in Coconut source)
                    _coconut_match_set_name_cleanup = _coconut.unmatched  #495 (line in Coconut source)
                    streams = _coconut.unmatched  #495 (line in Coconut source)
                    cleanup = _coconut.unmatched  #495 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #504 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #495 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #495 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((streams, cleanup))', _coconut_match_args, _coconut_match_kwargs)  #495 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #495 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list) or _coconut.isinstance(_coconut_match_temp_8, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_8, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_8) == 2)):  #495 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((streams, cleanup))', _coconut_match_args, _coconut_match_kwargs)  #495 (line in Coconut source)
                _coconut_match_set_name_streams = _coconut_match_temp_8[0]  #495 (line in Coconut source)
                _coconut_match_set_name_cleanup = _coconut_match_temp_8[1]  #495 (line in Coconut source)
                if _coconut_match_kwargs:  #495 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((streams, cleanup))', _coconut_match_args, _coconut_match_kwargs)  #495 (line in Coconut source)
                streams = _coconut_match_set_name_streams  #495 (line in Coconut source)
                cleanup = _coconut_match_set_name_cleanup  #495 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_8, _coconut.str_like_types)):  #495 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((streams, cleanup))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #495 (line in Coconut source)
                return Process(  #504 (line in Coconut source)
                            config, streams[0], streams[1], streams[2], ph, code, cleanup)  #505 (line in Coconut source)

        return _coconut_lambda_2  #495 (line in Coconut source)
    return _coconut_tail_call_of((bind))(newEmptyTMVarIO, (lambda code:  #495 (line in Coconut source)
        ((fmap)(  #503 (line in Coconut source)
            ((lambda _coconut_lambda_arg_0: ([(Process(  #504 (line in Coconut source)
                config, streams[0], streams[1], streams[2], ph, code, cleanup)) for  #505 (line in Coconut source)
            [streams, cleanup] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_1(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: code, )))),  #504 (line in Coconut source)
        (seqM)(  #498 (line in Coconut source)
        # (this thread waits even for a process that's been terminated)
        forkIO((bind)(waitForProcess(ph), (lambda result: atomically(putTMVar(code, result))))),  #497 (line in Coconut source)
        _connected(  #498 (line in Coconut source)
            list(zip([config.pcStdin, config.pcStdout, config.pcStderr], pipes)),  #499 (line in Coconut source)
            config,  #500 (line in Coconut source)
            _stopped(code, ph)))))))  #501 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_set_up)  #490 (line in Coconut source)


@_coconut_tco  #511 (line in Coconut source)
def _connected(  #511 (line in Coconut source)
    specs: T.List[T.Any],  #512 (line in Coconut source)
    config: T.Any,  #513 (line in Coconut source)
    stop: IO[T.Any]  #514 (line in Coconut source)
    ) -> IO[(_coconut.typing.Tuple[T.List[T.Any], IO[T.Any]])]:  #515 (line in Coconut source)
    """What each of specs gives, and what undoes them all, which happens if one fails."""  #516 (line in Coconut source)
    @_coconut_tco  #517 (line in Coconut source)
    @_coconut_match_params('2 _coconut_match_arg_0, _coconut_match_arg_1')  #517 (line in Coconut source)
    def _coconut_lambda_3(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #517 (line in Coconut source)
        if TYPE_CHECKING:  #517 (line in Coconut source)
            _coconut_match_set_name_done = _coconut.unmatched  #517 (line in Coconut source)
            _coconut_match_set_name_cleanup = _coconut.unmatched  #517 (line in Coconut source)
            _coconut_match_set_name_spec = _coconut.unmatched  #517 (line in Coconut source)
            _coconut_match_set_name_pipe = _coconut.unmatched  #517 (line in Coconut source)
            done = _coconut.unmatched  #517 (line in Coconut source)
            cleanup = _coconut.unmatched  #517 (line in Coconut source)
            spec = _coconut.unmatched  #517 (line in Coconut source)
            pipe = _coconut.unmatched  #517 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #517 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #517 (line in Coconut source)
        if not (_coconut_match_args_len == 2):  #517 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((done, cleanup), (spec, pipe))', _coconut_match_args, _coconut_match_kwargs)  #517 (line in Coconut source)
        _coconut_match_temp_9 = _coconut_match_args[0]  #517 (line in Coconut source)
        _coconut_match_temp_10 = _coconut_match_args[1]  #517 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list) or _coconut.isinstance(_coconut_match_temp_9, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_9, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_9) == 2)):  #517 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((done, cleanup), (spec, pipe))', _coconut_match_args, _coconut_match_kwargs)  #517 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list) or _coconut.isinstance(_coconut_match_temp_10, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_10, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_10) == 2)):  #517 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((done, cleanup), (spec, pipe))', _coconut_match_args, _coconut_match_kwargs)  #517 (line in Coconut source)
        _coconut_match_set_name_done = _coconut_match_temp_9[0]  #517 (line in Coconut source)
        _coconut_match_set_name_cleanup = _coconut_match_temp_9[1]  #517 (line in Coconut source)
        _coconut_match_set_name_spec = _coconut_match_temp_10[0]  #517 (line in Coconut source)
        _coconut_match_set_name_pipe = _coconut_match_temp_10[1]  #517 (line in Coconut source)
        if _coconut_match_kwargs:  #517 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((done, cleanup), (spec, pipe))', _coconut_match_args, _coconut_match_kwargs)  #517 (line in Coconut source)
        done = _coconut_match_set_name_done  #517 (line in Coconut source)
        cleanup = _coconut_match_set_name_cleanup  #517 (line in Coconut source)
        spec = _coconut_match_set_name_spec  #517 (line in Coconut source)
        pipe = _coconut_match_set_name_pipe  #517 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_9, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_10, _coconut.str_like_types)):  #517 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((done, cleanup), (spec, pipe))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #517 (line in Coconut source)
        if TYPE_CHECKING:  #517 (line in Coconut source)
            _coconut_lambda_4 = (lambda _coconut_lambda_arg_0: ([(([*done, x], (finally_)(undo, cleanup))) for [x, undo] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #520 (line in Coconut source)
        else:  #517 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #517 (line in Coconut source)
            def _coconut_lambda_4(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #517 (line in Coconut source)
                if TYPE_CHECKING:  #517 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut.unmatched  #517 (line in Coconut source)
                    _coconut_match_set_name_undo = _coconut.unmatched  #517 (line in Coconut source)
                    x = _coconut.unmatched  #520 (line in Coconut source)
                    undo = _coconut.unmatched  #520 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #520 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #517 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #517 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((x, undo))', _coconut_match_args, _coconut_match_kwargs)  #517 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0]  #517 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list) or _coconut.isinstance(_coconut_match_temp_11, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_11, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_11) == 2)):  #517 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((x, undo))', _coconut_match_args, _coconut_match_kwargs)  #517 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_11[0]  #517 (line in Coconut source)
                _coconut_match_set_name_undo = _coconut_match_temp_11[1]  #517 (line in Coconut source)
                if _coconut_match_kwargs:  #517 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((x, undo))', _coconut_match_args, _coconut_match_kwargs)  #517 (line in Coconut source)
                x = _coconut_match_set_name_x  #517 (line in Coconut source)
                undo = _coconut_match_set_name_undo  #517 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_11, _coconut.str_like_types)):  #517 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, undo))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #517 (line in Coconut source)
                return ([*done, x], (finally_)(undo, cleanup))  #520 (line in Coconut source)

        return _coconut_tail_call_of((fmap))(((lambda _coconut_lambda_arg_0: ([(([*done, x], (finally_)(undo, cleanup))) for [x, undo] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_4),  #520 (line in Coconut source)
                ((onException)(spec.ssCreate(config, pipe), cleanup)))  #519 (line in Coconut source)

    return _coconut_tail_call_of(foldM)((_coconut_lambda_3),  #517 (line in Coconut source)
        ([], stop),  #522 (line in Coconut source)
        specs)  #523 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_connected)  #511 (line in Coconut source)


@_coconut_tco  #527 (line in Coconut source)
def _stopped(code: TMVar[ExitCode], ph: ProcessHandle) -> IO[T.Any]:  #527 (line in Coconut source)
    """Terminates a process if it's running, and waits for it."""  #528 (line in Coconut source)
    return _coconut_tail_call_of((bind))(atomically(tryReadTMVar(code)),  #529 (line in Coconut source)
        (lambda found: IO.__pure__(()) if (isinstance)(found, Just) else (seqM)(terminateProcess(ph), atomically(  #530 (line in Coconut source)
            readTMVar(code)))))  #531 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_stopped)  #527 (line in Coconut source)


@_coconut_tco  #536 (line in Coconut source)
def stopProcess(p: Process[T.Any, T.Any, T.Any]) -> IO[Unit]:  #536 (line in Coconut source)
    """
    stopProcess :: MonadIO m => Process stdin stdout stderr -> m ()
    -- closes its pipes, and terminates it if it's still running
    """  #540 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(const(()), p.processCleanup)  #541 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stopProcess)  #536 (line in Coconut source)


_coconut_typevar_I_19 = _coconut.typing.TypeVar("_coconut_typevar_I_19", infer_variance=True)  #544 (line in Coconut source)
_coconut_typevar_O_19 = _coconut.typing.TypeVar("_coconut_typevar_O_19", infer_variance=True)  #544 (line in Coconut source)
_coconut_typevar_E_19 = _coconut.typing.TypeVar("_coconut_typevar_E_19", infer_variance=True)  #544 (line in Coconut source)
_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #544 (line in Coconut source)

@_coconut_tco  #551 (line in Coconut source)
def withProcessTerm(  #544 (line in Coconut source)
    pc: _coconut.typing.Union[ProcessConfig[_coconut_typevar_I_19, _coconut_typevar_O_19, _coconut_typevar_E_19], str],  #545 (line in Coconut source)
    action: _coconut.typing.Callable[[Process[_coconut_typevar_I_19, _coconut_typevar_O_19, _coconut_typevar_E_19]], IO[_coconut_typevar_A_4]]  #546 (line in Coconut source)
    ) -> IO[_coconut_typevar_A_4]:  #547 (line in Coconut source)
    """
    withProcessTerm :: MonadUnliftIO m => ProcessConfig stdin stdout stderr -> (Process stdin stdout stderr -> m a) -> m a
    -- terminates the process once action is done
    """  #551 (line in Coconut source)
    return _coconut_tail_call_of(bracket)(startProcess(pc), stopProcess, action)  #552 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withProcessTerm)  #544 (line in Coconut source)


_coconut_typevar_I_20 = _coconut.typing.TypeVar("_coconut_typevar_I_20", infer_variance=True)  #555 (line in Coconut source)
_coconut_typevar_O_20 = _coconut.typing.TypeVar("_coconut_typevar_O_20", infer_variance=True)  #555 (line in Coconut source)
_coconut_typevar_E_20 = _coconut.typing.TypeVar("_coconut_typevar_E_20", infer_variance=True)  #555 (line in Coconut source)
_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #555 (line in Coconut source)

@_coconut_tco  #562 (line in Coconut source)
def withProcessWait(  #555 (line in Coconut source)
    pc: _coconut.typing.Union[ProcessConfig[_coconut_typevar_I_20, _coconut_typevar_O_20, _coconut_typevar_E_20], str],  #556 (line in Coconut source)
    action: _coconut.typing.Callable[[Process[_coconut_typevar_I_20, _coconut_typevar_O_20, _coconut_typevar_E_20]], IO[_coconut_typevar_A_5]]  #557 (line in Coconut source)
    ) -> IO[_coconut_typevar_A_5]:  #558 (line in Coconut source)
    """
    withProcessWait :: MonadUnliftIO m => ProcessConfig stdin stdout stderr -> (Process stdin stdout stderr -> m a) -> m a
    -- waits for the process to finish once action is done
    """  #562 (line in Coconut source)
    return _coconut_tail_call_of(withProcessTerm)(pc, lambda p: (bind)(action(p), (lambda x: (fmap)(const(x), waitExitCode(p)))))  #563 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withProcessWait)  #555 (line in Coconut source)


_coconut_typevar_I_21 = _coconut.typing.TypeVar("_coconut_typevar_I_21", infer_variance=True)  #566 (line in Coconut source)
_coconut_typevar_O_21 = _coconut.typing.TypeVar("_coconut_typevar_O_21", infer_variance=True)  #566 (line in Coconut source)
_coconut_typevar_E_21 = _coconut.typing.TypeVar("_coconut_typevar_E_21", infer_variance=True)  #566 (line in Coconut source)
_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #566 (line in Coconut source)

@_coconut_tco  #573 (line in Coconut source)
def withProcessTerm_(  #566 (line in Coconut source)
    pc: _coconut.typing.Union[ProcessConfig[_coconut_typevar_I_21, _coconut_typevar_O_21, _coconut_typevar_E_21], str],  #567 (line in Coconut source)
    action: _coconut.typing.Callable[[Process[_coconut_typevar_I_21, _coconut_typevar_O_21, _coconut_typevar_E_21]], IO[_coconut_typevar_A_6]]  #568 (line in Coconut source)
    ) -> IO[_coconut_typevar_A_6]:  #569 (line in Coconut source)
    """
    withProcessTerm_ :: MonadUnliftIO m => ProcessConfig stdin stdout stderr -> (Process stdin stdout stderr -> m a) -> m a
    -- (being terminated counts as failing)
    """  #573 (line in Coconut source)
    return _coconut_tail_call_of(bracket)(startProcess(pc), lambda p: (finally_)(stopProcess(p), checkExitCode(p)), action)  #574 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withProcessTerm_)  #566 (line in Coconut source)


_coconut_typevar_I_22 = _coconut.typing.TypeVar("_coconut_typevar_I_22", infer_variance=True)  #577 (line in Coconut source)
_coconut_typevar_O_22 = _coconut.typing.TypeVar("_coconut_typevar_O_22", infer_variance=True)  #577 (line in Coconut source)
_coconut_typevar_E_22 = _coconut.typing.TypeVar("_coconut_typevar_E_22", infer_variance=True)  #577 (line in Coconut source)
_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #577 (line in Coconut source)

@_coconut_tco  #583 (line in Coconut source)
def withProcessWait_(  #577 (line in Coconut source)
    pc: _coconut.typing.Union[ProcessConfig[_coconut_typevar_I_22, _coconut_typevar_O_22, _coconut_typevar_E_22], str],  #578 (line in Coconut source)
    action: _coconut.typing.Callable[[Process[_coconut_typevar_I_22, _coconut_typevar_O_22, _coconut_typevar_E_22]], IO[_coconut_typevar_A_7]]  #579 (line in Coconut source)
    ) -> IO[_coconut_typevar_A_7]:  #580 (line in Coconut source)
    """
    withProcessWait_ :: MonadUnliftIO m => ProcessConfig stdin stdout stderr -> (Process stdin stdout stderr -> m a) -> m a
    """  #583 (line in Coconut source)
    return _coconut_tail_call_of(withProcessTerm)(pc, lambda p: (bind)(action(p), (lambda x: (fmap)(const(x), checkExitCode(p)))))  #584 (line in Coconut source)


# Exit codes:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withProcessWait_)  #577 (line in Coconut source)


class ExitCodeException(Exception):  #590 (line in Coconut source)
    """
    data ExitCodeException = ExitCodeException {
        eceExitCode :: ExitCode, eceProcessConfig :: ProcessConfig () () (), eceStdout :: ByteString, eceStderr :: ByteString
    }
    -- a process failed
    """  #596 (line in Coconut source)

    def __init__(  #598 (line in Coconut source)
        self,  #599 (line in Coconut source)
        eceExitCode: ExitCode,  #600 (line in Coconut source)
        eceProcessConfig: T.Any,  #601 (line in Coconut source)
        eceStdout: bytes=b"",  #602 (line in Coconut source)
        eceStderr: bytes=b""):  #603 (line in Coconut source)
        super().__init__(eceExitCode, eceProcessConfig, eceStdout, eceStderr)  #605 (line in Coconut source)
        self.eceExitCode = eceExitCode  # NOQA (an exception's fields)  #606 (line in Coconut source)
        self.eceProcessConfig = eceProcessConfig  # NOQA (an exception's fields)  #607 (line in Coconut source)
        self.eceStdout = eceStdout  # NOQA (an exception's fields)  #608 (line in Coconut source)
        self.eceStderr = eceStderr  # NOQA (an exception's fields)  #609 (line in Coconut source)


    def __str__(self) -> str:  #611 (line in Coconut source)
        # (without the environment, which could have secrets in it)
        return "".join([  #613 (line in Coconut source)
            f"Received {show(self.eceExitCode)} when running\n",  #614 (line in Coconut source)
            _described(self.eceProcessConfig.pcProcess._replace(env=nothing)),  #615 (line in Coconut source)
            "Standard output:\n\n" + self.eceStdout.decode(  #616 (line in Coconut source)
                errors="replace"  #617 (line in Coconut source)
            ) if self.eceStdout else "",  #618 (line in Coconut source)
            "Standard error:\n\n" + self.eceStderr.decode(  #619 (line in Coconut source)
                errors="replace"  #620 (line in Coconut source)
            ) if self.eceStderr else ""])  #621 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #613 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #613 (line in Coconut source)

def exitCodeExceptionNoOutput(  #625 (line in Coconut source)
    p: Process[T.Any, T.Any, T.Any],  #626 (line in Coconut source)
    code: ExitCode  #627 (line in Coconut source)
    ) -> ExitCodeException:  #628 (line in Coconut source)
    """
    exitCodeExceptionNoOutput :: Process stdin stdout stderr -> ExitCode -> ExitCodeException
    """  #631 (line in Coconut source)
    return ExitCodeException(code, p.processConfig)  #632 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(exitCodeExceptionNoOutput)  #625 (line in Coconut source)


@_coconut_tco  #635 (line in Coconut source)
def exitCodeExceptionWithOutput(  #635 (line in Coconut source)
    p: Process[T.Any, STM[bytes], STM[bytes]]  #636 (line in Coconut source)
    ) -> IO[ExitCodeException]:  #637 (line in Coconut source)
    """
    exitCodeExceptionWithOutput :: MonadIO m => Process stdin (STM ByteString) (STM ByteString) -> m ExitCodeException
    """  #640 (line in Coconut source)
    if TYPE_CHECKING:  #641 (line in Coconut source)
        _coconut_lambda_5 = (lambda _coconut_lambda_arg_0: ([(ExitCodeException(code, p.processConfig, out, err)) for [code, out, err] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #642 (line in Coconut source)
    else:  #641 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #641 (line in Coconut source)
        def _coconut_lambda_5(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #641 (line in Coconut source)
            if TYPE_CHECKING:  #641 (line in Coconut source)
                _coconut_match_set_name_code = _coconut.unmatched  #641 (line in Coconut source)
                _coconut_match_set_name_out = _coconut.unmatched  #641 (line in Coconut source)
                _coconut_match_set_name_err = _coconut.unmatched  #641 (line in Coconut source)
                code = _coconut.unmatched  #642 (line in Coconut source)
                out = _coconut.unmatched  #642 (line in Coconut source)
                err = _coconut.unmatched  #642 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #641 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #641 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #641 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((code, out, err))', _coconut_match_args, _coconut_match_kwargs)  #641 (line in Coconut source)
            _coconut_match_temp_12 = _coconut_match_args[0]  #641 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list) or _coconut.isinstance(_coconut_match_temp_12, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_12, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_12) == 3)):  #641 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((code, out, err))', _coconut_match_args, _coconut_match_kwargs)  #641 (line in Coconut source)
            _coconut_match_set_name_code = _coconut_match_temp_12[0]  #641 (line in Coconut source)
            _coconut_match_set_name_out = _coconut_match_temp_12[1]  #641 (line in Coconut source)
            _coconut_match_set_name_err = _coconut_match_temp_12[2]  #641 (line in Coconut source)
            if _coconut_match_kwargs:  #641 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((code, out, err))', _coconut_match_args, _coconut_match_kwargs)  #641 (line in Coconut source)
            code = _coconut_match_set_name_code  #641 (line in Coconut source)
            out = _coconut_match_set_name_out  #641 (line in Coconut source)
            err = _coconut_match_set_name_err  #641 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_12, _coconut.str_like_types)):  #641 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((code, out, err))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #641 (line in Coconut source)
            return ExitCodeException(code, p.processConfig, out, err)  #642 (line in Coconut source)

    return _coconut_tail_call_of((fmap))(  #641 (line in Coconut source)
        ((lambda _coconut_lambda_arg_0: ([(ExitCodeException(code, p.processConfig, out, err)) for [code, out, err] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_5),  #642 (line in Coconut source)
        atomically(_all_of(waitExitCodeSTM(p), getStdout(p), getStderr(p))))  #641 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(exitCodeExceptionWithOutput)  #635 (line in Coconut source)


@_coconut_tco  #646 (line in Coconut source)
def waitExitCodeSTM(p: Process[T.Any, T.Any, T.Any]) -> STM[ExitCode]:  #646 (line in Coconut source)
    """
    waitExitCodeSTM :: Process stdin stdout stderr -> STM ExitCode
    """  #649 (line in Coconut source)
    return _coconut_tail_call_of(readTMVar)(p.processExitCode)  #650 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitExitCodeSTM)  #646 (line in Coconut source)


@_coconut_tco  #653 (line in Coconut source)
def waitExitCode(p: Process[T.Any, T.Any, T.Any]) -> IO[ExitCode]:  #653 (line in Coconut source)
    """
    waitExitCode :: MonadIO m => Process stdin stdout stderr -> m ExitCode
    """  #656 (line in Coconut source)
    return _coconut_tail_call_of(atomically)(waitExitCodeSTM(p))  #657 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(waitExitCode)  #653 (line in Coconut source)


@_coconut_tco  #660 (line in Coconut source)
def getExitCodeSTM(p: Process[T.Any, T.Any, T.Any]) -> STM[Maybe[ExitCode]]:  #660 (line in Coconut source)
    """
    getExitCodeSTM :: Process stdin stdout stderr -> STM (Maybe ExitCode)
    """  #663 (line in Coconut source)
    return _coconut_tail_call_of(tryReadTMVar)(p.processExitCode)  #664 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getExitCodeSTM)  #660 (line in Coconut source)


@_coconut_tco  #667 (line in Coconut source)
def getExitCode(p: Process[T.Any, T.Any, T.Any]) -> IO[Maybe[ExitCode]]:  #667 (line in Coconut source)
    """
    getExitCode :: MonadIO m => Process stdin stdout stderr -> m (Maybe ExitCode)
    -- Nothing if it's still running
    """  #671 (line in Coconut source)
    return _coconut_tail_call_of(atomically)(getExitCodeSTM(p))  #672 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getExitCode)  #667 (line in Coconut source)


@_coconut_tco  #675 (line in Coconut source)
def checkExitCodeSTM(p: Process[T.Any, T.Any, T.Any]) -> STM[Unit]:  #675 (line in Coconut source)
    """
    checkExitCodeSTM :: Process stdin stdout stderr -> STM ()
    """  #678 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(const(()), _checked(p, STM.__pure__(b""), STM.__pure__(b"")))  #679 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkExitCodeSTM)  #675 (line in Coconut source)


@_coconut_tco  #682 (line in Coconut source)
def checkExitCode(p: Process[T.Any, T.Any, T.Any]) -> IO[Unit]:  #682 (line in Coconut source)
    """
    checkExitCode :: MonadIO m => Process stdin stdout stderr -> m ()
    -- waits for the process, and throws an ExitCodeException if it failed
    """  #686 (line in Coconut source)
    return _coconut_tail_call_of(atomically)(checkExitCodeSTM(p))  #687 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkExitCode)  #682 (line in Coconut source)


@_coconut_tco  #690 (line in Coconut source)
def _checked(  #690 (line in Coconut source)
    p: Process[T.Any, T.Any, T.Any],  #691 (line in Coconut source)
    stdout: STM[bytes],  #692 (line in Coconut source)
    stderr: STM[bytes]  #693 (line in Coconut source)
    ) -> STM[(_coconut.typing.Tuple[bytes, bytes])]:  #694 (line in Coconut source)
    """The output of a process, unless it fails."""  #695 (line in Coconut source)
    @_coconut_tco  #696 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #696 (line in Coconut source)
    def _coconut_lambda_6(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #696 (line in Coconut source)
        if TYPE_CHECKING:  #696 (line in Coconut source)
            _coconut_match_set_name_code = _coconut.unmatched  #696 (line in Coconut source)
            _coconut_match_set_name_out = _coconut.unmatched  #696 (line in Coconut source)
            _coconut_match_set_name_err = _coconut.unmatched  #696 (line in Coconut source)
            code = _coconut.unmatched  #696 (line in Coconut source)
            out = _coconut.unmatched  #696 (line in Coconut source)
            err = _coconut.unmatched  #696 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #696 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #696 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #696 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((code, out, err))', _coconut_match_args, _coconut_match_kwargs)  #696 (line in Coconut source)
        _coconut_match_temp_13 = _coconut_match_args[0]  #696 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list) or _coconut.isinstance(_coconut_match_temp_13, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_13, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_13) == 3)):  #696 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((code, out, err))', _coconut_match_args, _coconut_match_kwargs)  #696 (line in Coconut source)
        _coconut_match_set_name_code = _coconut_match_temp_13[0]  #696 (line in Coconut source)
        _coconut_match_set_name_out = _coconut_match_temp_13[1]  #696 (line in Coconut source)
        _coconut_match_set_name_err = _coconut_match_temp_13[2]  #696 (line in Coconut source)
        if _coconut_match_kwargs:  #696 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((code, out, err))', _coconut_match_args, _coconut_match_kwargs)  #696 (line in Coconut source)
        code = _coconut_match_set_name_code  #696 (line in Coconut source)
        out = _coconut_match_set_name_out  #696 (line in Coconut source)
        err = _coconut_match_set_name_err  #696 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_13, _coconut.str_like_types)):  #696 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((code, out, err))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #696 (line in Coconut source)
        if (isinstance)(code, ExitSuccess):  #697 (line in Coconut source)
            return _coconut_tail_call_of(STM.__pure__)((out, err))  #697 (line in Coconut source)
        return _coconut_tail_call_of(throwSTM)(ExitCodeException(code, p.processConfig, out, err))  #698 (line in Coconut source)

    return _coconut_tail_call_of((bind))(_all_of(waitExitCodeSTM(p), stdout, stderr), (_coconut_lambda_6))  #696 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_checked)  #690 (line in Coconut source)


@_coconut_tco  #702 (line in Coconut source)
def _all_of(*stms: STM[T.Any]) -> STM[T.Any]:  #702 (line in Coconut source)
    return _coconut_tail_call_of(foldM)(lambda done, stm: (fmap)(lambda x: (*done, x), stm), (), stms)  #703 (line in Coconut source)


# Running a process to the end:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_all_of)  #702 (line in Coconut source)


@_coconut_tco  #709 (line in Coconut source)
def runProcess(pc: _coconut.typing.Union[ProcessConfig[T.Any, T.Any, T.Any], str]) -> IO[ExitCode]:  #709 (line in Coconut source)
    """
    runProcess :: MonadIO m => ProcessConfig stdin stdout stderr -> m ExitCode
    """  #712 (line in Coconut source)
    return _coconut_tail_call_of(withProcessTerm)(pc, waitExitCode)  #713 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runProcess)  #709 (line in Coconut source)


@_coconut_tco  #716 (line in Coconut source)
def runProcess_(pc: _coconut.typing.Union[ProcessConfig[T.Any, T.Any, T.Any], str]) -> IO[Unit]:  #716 (line in Coconut source)
    """
    runProcess_ :: MonadIO m => ProcessConfig stdin stdout stderr -> m ()
    """  #719 (line in Coconut source)
    return _coconut_tail_call_of(withProcessTerm)(pc, checkExitCode)  #720 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runProcess_)  #716 (line in Coconut source)


@_coconut_tco  #723 (line in Coconut source)
def readProcess(  #723 (line in Coconut source)
    pc: _coconut.typing.Union[ProcessConfig[T.Any, T.Any, T.Any], str]  #724 (line in Coconut source)
    ) -> IO[(_coconut.typing.Tuple[ExitCode, bytes, bytes])]:  #725 (line in Coconut source)
    """
    readProcess :: MonadIO m => ProcessConfig stdin stdoutIgnored stderrIgnored -> m (ExitCode, ByteString, ByteString)
    """  #728 (line in Coconut source)
    return _coconut_tail_call_of(withProcessTerm)(  #729 (line in Coconut source)
        _reading_both(pc),  #730 (line in Coconut source)
        lambda p: atomically(_all_of(waitExitCodeSTM(p), getStdout(p), getStderr(p))))  #731 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readProcess)  #723 (line in Coconut source)


@_coconut_tco  #735 (line in Coconut source)
def readProcess_(pc: _coconut.typing.Union[ProcessConfig[T.Any, T.Any, T.Any], str]) -> IO[(_coconut.typing.Tuple[bytes, bytes])]:  #735 (line in Coconut source)
    """
    readProcess_ :: MonadIO m => ProcessConfig stdin stdoutIgnored stderrIgnored -> m (ByteString, ByteString)
    """  #738 (line in Coconut source)
    return _coconut_tail_call_of(withProcessTerm)(  #739 (line in Coconut source)
        _reading_both(pc), lambda p: atomically(_checked(p, getStdout(p), getStderr(p))))  #740 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readProcess_)  #735 (line in Coconut source)


@_coconut_tco  #744 (line in Coconut source)
def _reading_both(pc: T.Any) -> ProcessConfig[T.Any, STM[bytes], STM[bytes]]:  #744 (line in Coconut source)
    return _coconut_tail_call_of((setStderr))(byteStringOutput,  #747 (line in Coconut source)
        (setStdout)(byteStringOutput, pc))  #746 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_reading_both)  #744 (line in Coconut source)


@_coconut_tco  #751 (line in Coconut source)
def readProcessStdout(  #751 (line in Coconut source)
    pc: _coconut.typing.Union[ProcessConfig[T.Any, T.Any, T.Any], str]  #752 (line in Coconut source)
    ) -> IO[(_coconut.typing.Tuple[ExitCode, bytes])]:  #753 (line in Coconut source)
    """
    readProcessStdout :: MonadIO m => ProcessConfig stdin stdoutIgnored stderr -> m (ExitCode, ByteString)
    """  #756 (line in Coconut source)
    return _coconut_tail_call_of(withProcessTerm)(  #757 (line in Coconut source)
        setStdout(byteStringOutput, pc),  #758 (line in Coconut source)
        lambda p: atomically(_all_of(waitExitCodeSTM(p), getStdout(p))))  #759 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readProcessStdout)  #751 (line in Coconut source)


@_coconut_tco  #763 (line in Coconut source)
def readProcessStdout_(pc: _coconut.typing.Union[ProcessConfig[T.Any, T.Any, T.Any], str]) -> IO[bytes]:  #763 (line in Coconut source)
    """
    readProcessStdout_ :: MonadIO m => ProcessConfig stdin stdoutIgnored stderr -> m ByteString
    """  #766 (line in Coconut source)
    def _coconut_lambda_builder_2(_coconut_lambda_locals_2, _coconut_lambda_refs_2):  #767 (line in Coconut source)
        if TYPE_CHECKING:  #767 (line in Coconut source)
            p = _coconut.typing.cast(_coconut.typing.Any, None)  #767 (line in Coconut source)
        else:  #767 (line in Coconut source)
            try: p = _coconut_lambda_locals_2['p'] if 'p' in _coconut_lambda_locals_2 else _coconut_lambda_refs_2()[0]()  #767 (line in Coconut source)
            except _coconut.NameError: pass  #767 (line in Coconut source)
        if TYPE_CHECKING:  #767 (line in Coconut source)
            _coconut_lambda_7 = (lambda _coconut_lambda_arg_0: ([(out) for [out, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #770 (line in Coconut source)
        else:  #767 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #767 (line in Coconut source)
            def _coconut_lambda_7(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #767 (line in Coconut source)
                if TYPE_CHECKING:  #767 (line in Coconut source)
                    _coconut_match_set_name_out = _coconut.unmatched  #767 (line in Coconut source)
                    out = _coconut.unmatched  #770 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #770 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #767 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #767 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((out, _))', _coconut_match_args, _coconut_match_kwargs)  #767 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0]  #767 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list) or _coconut.isinstance(_coconut_match_temp_14, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_14, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_14) == 2)):  #767 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((out, _))', _coconut_match_args, _coconut_match_kwargs)  #767 (line in Coconut source)
                _coconut_match_set_name_out = _coconut_match_temp_14[0]  #767 (line in Coconut source)
                if _coconut_match_kwargs:  #767 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((out, _))', _coconut_match_args, _coconut_match_kwargs)  #767 (line in Coconut source)
                out = _coconut_match_set_name_out  #767 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_14, _coconut.str_like_types)):  #767 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((out, _))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #767 (line in Coconut source)
                return out  #770 (line in Coconut source)

        return _coconut_lambda_7  #767 (line in Coconut source)
    return _coconut_tail_call_of(withProcessTerm)(  #767 (line in Coconut source)
        setStdout(byteStringOutput, pc),  #768 (line in Coconut source)
        lambda p: atomically(  #769 (line in Coconut source)
            (fmap)(((lambda _coconut_lambda_arg_0: ([(out) for [out, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_2(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: p, )))), _checked(p, getStdout(p), STM.__pure__(b"")))))  #770 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readProcessStdout_)  #763 (line in Coconut source)


@_coconut_tco  #775 (line in Coconut source)
def readProcessStderr(  #775 (line in Coconut source)
    pc: _coconut.typing.Union[ProcessConfig[T.Any, T.Any, T.Any], str]  #776 (line in Coconut source)
    ) -> IO[(_coconut.typing.Tuple[ExitCode, bytes])]:  #777 (line in Coconut source)
    """
    readProcessStderr :: MonadIO m => ProcessConfig stdin stdout stderrIgnored -> m (ExitCode, ByteString)
    """  #780 (line in Coconut source)
    return _coconut_tail_call_of(withProcessTerm)(  #781 (line in Coconut source)
        setStderr(byteStringOutput, pc),  #782 (line in Coconut source)
        lambda p: atomically(_all_of(waitExitCodeSTM(p), getStderr(p))))  #783 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readProcessStderr)  #775 (line in Coconut source)


@_coconut_tco  #787 (line in Coconut source)
def readProcessStderr_(pc: _coconut.typing.Union[ProcessConfig[T.Any, T.Any, T.Any], str]) -> IO[bytes]:  #787 (line in Coconut source)
    """
    readProcessStderr_ :: MonadIO m => ProcessConfig stdin stdout stderrIgnored -> m ByteString
    """  #790 (line in Coconut source)
    def _coconut_lambda_builder_3(_coconut_lambda_locals_3, _coconut_lambda_refs_3):  #791 (line in Coconut source)
        if TYPE_CHECKING:  #791 (line in Coconut source)
            p = _coconut.typing.cast(_coconut.typing.Any, None)  #791 (line in Coconut source)
        else:  #791 (line in Coconut source)
            try: p = _coconut_lambda_locals_3['p'] if 'p' in _coconut_lambda_locals_3 else _coconut_lambda_refs_3()[0]()  #791 (line in Coconut source)
            except _coconut.NameError: pass  #791 (line in Coconut source)
        if TYPE_CHECKING:  #791 (line in Coconut source)
            _coconut_lambda_8 = (lambda _coconut_lambda_arg_0: ([(err) for [_coconut_wildcard, err] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #794 (line in Coconut source)
        else:  #791 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #791 (line in Coconut source)
            def _coconut_lambda_8(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #791 (line in Coconut source)
                if TYPE_CHECKING:  #791 (line in Coconut source)
                    _coconut_match_set_name_err = _coconut.unmatched  #791 (line in Coconut source)
                    err = _coconut.unmatched  #794 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #794 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #791 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #791 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((_, err))', _coconut_match_args, _coconut_match_kwargs)  #791 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0]  #791 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list) or _coconut.isinstance(_coconut_match_temp_15, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_15, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_15) == 2)):  #791 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((_, err))', _coconut_match_args, _coconut_match_kwargs)  #791 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_match_temp_15[1]  #791 (line in Coconut source)
                if _coconut_match_kwargs:  #791 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((_, err))', _coconut_match_args, _coconut_match_kwargs)  #791 (line in Coconut source)
                err = _coconut_match_set_name_err  #791 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_15, _coconut.str_like_types)):  #791 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((_, err))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #791 (line in Coconut source)
                return err  #794 (line in Coconut source)

        return _coconut_lambda_8  #791 (line in Coconut source)
    return _coconut_tail_call_of(withProcessTerm)(  #791 (line in Coconut source)
        setStderr(byteStringOutput, pc),  #792 (line in Coconut source)
        lambda p: atomically(  #793 (line in Coconut source)
            (fmap)(((lambda _coconut_lambda_arg_0: ([(err) for [_coconut_wildcard, err] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_3(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: p, )))), _checked(p, STM.__pure__(b""), getStderr(p)))))  #794 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readProcessStderr_)  #787 (line in Coconut source)


@_coconut_tco  #799 (line in Coconut source)
def _interleaved(pc: T.Any) -> ProcessConfig[T.Any, STM[bytes], T.Any]:  #799 (line in Coconut source)
    """With its errors going wherever its output does."""  #800 (line in Coconut source)
    return _coconut_tail_call_of((setStderr))(useHandleOpen(_subprocess.STDOUT), pc)  #801 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_interleaved)  #799 (line in Coconut source)


@_coconut_tco  #804 (line in Coconut source)
def readProcessInterleaved(  #804 (line in Coconut source)
    pc: _coconut.typing.Union[ProcessConfig[T.Any, T.Any, T.Any], str]  #805 (line in Coconut source)
    ) -> IO[(_coconut.typing.Tuple[ExitCode, bytes])]:  #806 (line in Coconut source)
    """
    readProcessInterleaved :: MonadIO m => ProcessConfig stdin stdoutIgnored stderrIgnored -> m (ExitCode, ByteString)
    -- the output and errors together, in the order they were written
    """  #810 (line in Coconut source)
    return _coconut_tail_call_of(readProcessStdout)(_interleaved(pc))  #811 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readProcessInterleaved)  #804 (line in Coconut source)


@_coconut_tco  #814 (line in Coconut source)
def readProcessInterleaved_(pc: _coconut.typing.Union[ProcessConfig[T.Any, T.Any, T.Any], str]) -> IO[bytes]:  #814 (line in Coconut source)
    """
    readProcessInterleaved_ :: MonadIO m => ProcessConfig stdin stdoutIgnored stderrIgnored -> m ByteString
    """  #817 (line in Coconut source)
    return _coconut_tail_call_of(readProcessStdout_)(_interleaved(pc))  #818 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readProcessInterleaved_)  #814 (line in Coconut source)


__all__ = [  #821 (line in Coconut source)
    "Handle",  #822 (line in Coconut source)
    "ExitCode",  #823 (line in Coconut source)
    "ExitSuccess",  #824 (line in Coconut source)
    "ExitFailure",  #825 (line in Coconut source)
    "StdStream",  #826 (line in Coconut source)
    "Inherit",  #827 (line in Coconut source)
    "UseHandle",  #828 (line in Coconut source)
    "CreatePipe",  #829 (line in Coconut source)
    "NoStream",  #830 (line in Coconut source)
    "readProcess_",  #831 (line in Coconut source)
    "StreamSpec",  #832 (line in Coconut source)
    "mkStreamSpec",  #833 (line in Coconut source)
    "mkPipeStreamSpec",  #834 (line in Coconut source)
    "inherit",  #835 (line in Coconut source)
    "nullStream",  #836 (line in Coconut source)
    "closed",  #837 (line in Coconut source)
    "byteStringInput",  #838 (line in Coconut source)
    "ByteStringOutputException",  #839 (line in Coconut source)
    "byteStringOutput",  #840 (line in Coconut source)
    "createPipe",  #841 (line in Coconut source)
    "useHandleOpen",  #842 (line in Coconut source)
    "useHandleClose",  #843 (line in Coconut source)
    "ProcessConfig",  #844 (line in Coconut source)
    "proc",  #845 (line in Coconut source)
    "shell",  #846 (line in Coconut source)
    "setStdin",  #847 (line in Coconut source)
    "setStdout",  #848 (line in Coconut source)
    "setStderr",  #849 (line in Coconut source)
    "setWorkingDir",  #850 (line in Coconut source)
    "setWorkingDirInherit",  #851 (line in Coconut source)
    "setEnv",  #852 (line in Coconut source)
    "setEnvInherit",  #853 (line in Coconut source)
    "setCloseFds",  #854 (line in Coconut source)
    "setCreateGroup",  #855 (line in Coconut source)
    "setNewSession",  #856 (line in Coconut source)
    "setChildGroup",  #857 (line in Coconut source)
    "setChildGroupInherit",  #858 (line in Coconut source)
    "setChildUser",  #859 (line in Coconut source)
    "setChildUserInherit",  #860 (line in Coconut source)
    "Process",  #861 (line in Coconut source)
    "unsafeProcessHandle",  #862 (line in Coconut source)
    "getStdin",  #863 (line in Coconut source)
    "getStdout",  #864 (line in Coconut source)
    "getStderr",  #865 (line in Coconut source)
    "getPid",  #866 (line in Coconut source)
    "startProcess",  #867 (line in Coconut source)
    "stopProcess",  #868 (line in Coconut source)
    "withProcessTerm",  #869 (line in Coconut source)
    "withProcessWait",  #870 (line in Coconut source)
    "withProcessTerm_",  #871 (line in Coconut source)
    "withProcessWait_",  #872 (line in Coconut source)
    "ExitCodeException",  #873 (line in Coconut source)
    "exitCodeExceptionNoOutput",  #874 (line in Coconut source)
    "exitCodeExceptionWithOutput",  #875 (line in Coconut source)
    "waitExitCodeSTM",  #876 (line in Coconut source)
    "waitExitCode",  #877 (line in Coconut source)
    "getExitCodeSTM",  #878 (line in Coconut source)
    "getExitCode",  #879 (line in Coconut source)
    "checkExitCodeSTM",  #880 (line in Coconut source)
    "checkExitCode",  #881 (line in Coconut source)
    "runProcess",  #882 (line in Coconut source)
    "runProcess_",  #883 (line in Coconut source)
    "readProcess",  #884 (line in Coconut source)
    "readProcessStdout",  #885 (line in Coconut source)
    "readProcessStdout_",  #886 (line in Coconut source)
    "readProcessStderr",  #887 (line in Coconut source)
    "readProcessStderr_",  #888 (line in Coconut source)
    "readProcessInterleaved",  #889 (line in Coconut source)
    "readProcessInterleaved_"]  #890 (line in Coconut source)
