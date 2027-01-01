#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc7054245

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Data/Conduit/Process.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Conduit.Process (from the conduit-extra package): running other programs,
whose input and output are streams.

    code, lines = unIO(sourceCmdWithConsumer("ls -l", linesUnboundedAsciiC .| lengthC))
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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



if TYPE_CHECKING:  #8 (line in Coconut source)
    import typing as T  #8 (line in Coconut source)
else:  #8 (line in Coconut source)
    try:  #8 (line in Coconut source)
        T = _coconut.typing  #8 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #8 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #8 (line in Coconut source)

import prelude.System.IO as _IO  #10 (line in Coconut source)
from prelude.base.classes import bind  #11 (line in Coconut source)
from prelude.base.classes import pure  #11 (line in Coconut source)
from prelude.base.classes import seqM  #11 (line in Coconut source)
from prelude.base.classes import liftIO  #11 (line in Coconut source)
from prelude.base.io import IO  #12 (line in Coconut source)
from prelude.base.windows import is_closed  #13 (line in Coconut source)
from prelude.base.types import Unit  #14 (line in Coconut source)
from prelude.base.types import Just  #14 (line in Coconut source)
from prelude.base.types import nothing  #14 (line in Coconut source)
from prelude.Control.Concurrent.Async import concurrently  #15 (line in Coconut source)
from prelude.Control.Exception import bracket  #16 (line in Coconut source)
from prelude.Control.Exception import catch  #16 (line in Coconut source)
from prelude.Control.Exception import finally_  #16 (line in Coconut source)
from prelude.Control.Exception import onException  #16 (line in Coconut source)
from prelude.Control.Exception import throwIO  #16 (line in Coconut source)
from prelude.Data.Conduit import Sink  #17 (line in Coconut source)
from prelude.Data.Conduit import Source  #17 (line in Coconut source)
from prelude.Data.Conduit import awaitForever  #17 (line in Coconut source)
from prelude.Data.Conduit import fuse  #17 (line in Coconut source)
from prelude.Data.Conduit import runConduit  #17 (line in Coconut source)
from prelude.Data.Conduit import _Action  #17 (line in Coconut source)
from prelude.Data.Conduit.Combinators import sourceHandle  #18 (line in Coconut source)
from prelude.System.Exit import ExitCode  #19 (line in Coconut source)
from prelude.System.Exit import ExitSuccess  #19 (line in Coconut source)
from prelude.System.Process import CreatePipe  #20 (line in Coconut source)
from prelude.System.Process import CreateProcess  #20 (line in Coconut source)
from prelude.System.Process import ProcessHandle  #20 (line in Coconut source)
from prelude.System.Process import cleanupProcess  #20 (line in Coconut source)
from prelude.System.Process import createProcess  #20 (line in Coconut source)
from prelude.System.Process import shell  #20 (line in Coconut source)
from prelude.System.Process import terminateProcess  #20 (line in Coconut source)
from prelude.System.Process import waitForProcess  #20 (line in Coconut source)
import prelude.Data.ByteString as _B  #30 (line in Coconut source)


class ProcessExitedUnsuccessfully(Exception):  #33 (line in Coconut source)
    """
    data ProcessExitedUnsuccessfully = ProcessExitedUnsuccessfully CreateProcess ExitCode
    """  #36 (line in Coconut source)

    def __init__(self, process: CreateProcess, exitCode: ExitCode) -> None:  #38 (line in Coconut source)
        super().__init__(process, exitCode)  #39 (line in Coconut source)
        self.process = process  # NOQA (an exception's own fields)  #40 (line in Coconut source)
        self.exitCode = exitCode  # NOQA  #41 (line in Coconut source)


    def __str__(self) -> str:  #43 (line in Coconut source)
        return (f"process exited with {self.exitCode!r}: {self.process.cmdspec!r}")  #44 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #43 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #43 (line in Coconut source)

_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #48 (line in Coconut source)

@_coconut_tco  #55 (line in Coconut source)
def sourceProcessWithConsumer(  #48 (line in Coconut source)
    cp: CreateProcess,  #49 (line in Coconut source)
    consumer: Sink[bytes, _coconut_typevar_R_0]  #50 (line in Coconut source)
    ) -> IO[(_coconut.typing.Tuple[ExitCode, _coconut_typevar_R_0])]:  #51 (line in Coconut source)
    """
    sourceProcessWithConsumer :: MonadIO m => CreateProcess -> ConduitT ByteString Void m a -> m (ExitCode, a)
    -- runs a process, and consumer on what it writes to stdout
    """  #55 (line in Coconut source)
    @_coconut_tco  #56 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #56 (line in Coconut source)
    def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #56 (line in Coconut source)
        if TYPE_CHECKING:  #56 (line in Coconut source)
            _coconut_match_set_name__in = _coconut.unmatched  #56 (line in Coconut source)
            _coconut_match_set_name_stdout = _coconut.unmatched  #56 (line in Coconut source)
            _coconut_match_set_name__err = _coconut.unmatched  #56 (line in Coconut source)
            _coconut_match_set_name_ph = _coconut.unmatched  #56 (line in Coconut source)
            _in = _coconut.unmatched  #56 (line in Coconut source)
            stdout = _coconut.unmatched  #56 (line in Coconut source)
            _err = _coconut.unmatched  #56 (line in Coconut source)
            ph = _coconut.unmatched  #56 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #56 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #56 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #56 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((_in, Just(stdout), _err, ph))', _coconut_match_args, _coconut_match_kwargs)  #56 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_args[0]  #56 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 4)):  #56 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((_in, Just(stdout), _err, ph))', _coconut_match_args, _coconut_match_kwargs)  #56 (line in Coconut source)
        _coconut_match_set_name__in = _coconut_match_temp_0[0]  #56 (line in Coconut source)
        _coconut_match_temp_1 = _coconut_match_temp_0[1]  #56 (line in Coconut source)
        _coconut_match_set_name__err = _coconut_match_temp_0[2]  #56 (line in Coconut source)
        _coconut_match_set_name_ph = _coconut_match_temp_0[3]  #56 (line in Coconut source)
        if not (_coconut.isinstance(_coconut_match_temp_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #56 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((_in, Just(stdout), _err, ph))', _coconut_match_args, _coconut_match_kwargs)  #56 (line in Coconut source)
        _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #56 (line in Coconut source)
        if _coconut_match_temp_2 is None:  #56 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((_in, Just(stdout), _err, ph))', _coconut_match_args, _coconut_match_kwargs, (_coconut_match_temp_1, Just, 'Just', 1, ()))  #56 (line in Coconut source)
        _coconut_match_set_name_stdout = _coconut_match_temp_2[0]  #56 (line in Coconut source)
        if _coconut_match_kwargs:  #56 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((_in, Just(stdout), _err, ph))', _coconut_match_args, _coconut_match_kwargs)  #56 (line in Coconut source)
        _in = _coconut_match_set_name__in  #56 (line in Coconut source)
        stdout = _coconut_match_set_name_stdout  #56 (line in Coconut source)
        _err = _coconut_match_set_name__err  #56 (line in Coconut source)
        ph = _coconut_match_set_name_ph  #56 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #56 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((_in, Just(stdout), _err, ph))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #56 (line in Coconut source)
        return _coconut_tail_call_of((bind))(  #58 (line in Coconut source)
            finally_(runConduit(fuse(sourceHandle(stdout), consumer)), _IO.hClose(stdout)),  #57 (line in Coconut source)
            _coconut_partial(_with_exit, ph))  #58 (line in Coconut source)

    return _coconut_tail_call_of(bracket)(createProcess(cp._replace(std_out=CreatePipe())), cleanupProcess, _coconut_lambda_0)  #56 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sourceProcessWithConsumer)  #48 (line in Coconut source)


@_coconut_tco  #62 (line in Coconut source)
def _with_exit(ph: ProcessHandle, result: T.Any) -> IO[T.Any]:  #62 (line in Coconut source)
    return _coconut_tail_call_of(waitForProcess(ph).__fmap__)(lambda code: (code, result))  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_exit)  #62 (line in Coconut source)


_coconut_typevar_R_1 = _coconut.typing.TypeVar("_coconut_typevar_R_1", infer_variance=True)  #66 (line in Coconut source)

@_coconut_tco  #73 (line in Coconut source)
def sourceCmdWithConsumer(  #66 (line in Coconut source)
    command: str,  #67 (line in Coconut source)
    consumer: Sink[bytes, _coconut_typevar_R_1]  #68 (line in Coconut source)
    ) -> IO[(_coconut.typing.Tuple[ExitCode, _coconut_typevar_R_1])]:  #69 (line in Coconut source)
    """
    sourceCmdWithConsumer :: MonadIO m => String -> ConduitT ByteString Void m a -> m (ExitCode, a)
    -- sourceProcessWithConsumer, on a command for the shell
    """  #73 (line in Coconut source)
    return _coconut_tail_call_of(sourceProcessWithConsumer)(shell(command), consumer)  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sourceCmdWithConsumer)  #66 (line in Coconut source)


@_coconut_tco  #77 (line in Coconut source)
def _feeding(handle: T.Any) -> Sink[bytes, Unit]:  #77 (line in Coconut source)
    """Writes to a process as soon as there's something to write."""  #78 (line in Coconut source)
    return _coconut_tail_call_of(awaitForever)(lambda bs: _Action(liftIO((seqM)(_B.hPut(handle, bs), _IO.hFlush(handle)))))  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_feeding)  #77 (line in Coconut source)


@_coconut_tco  #82 (line in Coconut source)
def _piped(cp: CreateProcess, use: _coconut.typing.Callable[..., IO[T.Any]]) -> IO[T.Any]:  #82 (line in Coconut source)
    """use on the three pipes and the handle of a new process."""  #83 (line in Coconut source)
    @_coconut_tco  #84 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #84 (line in Coconut source)
    def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #84 (line in Coconut source)
        if TYPE_CHECKING:  #84 (line in Coconut source)
            _coconut_match_set_name_stdin = _coconut.unmatched  #84 (line in Coconut source)
            _coconut_match_set_name_stdout = _coconut.unmatched  #84 (line in Coconut source)
            _coconut_match_set_name_stderr = _coconut.unmatched  #84 (line in Coconut source)
            _coconut_match_set_name_ph = _coconut.unmatched  #84 (line in Coconut source)
            stdin = _coconut.unmatched  #84 (line in Coconut source)
            stdout = _coconut.unmatched  #84 (line in Coconut source)
            stderr = _coconut.unmatched  #84 (line in Coconut source)
            ph = _coconut.unmatched  #84 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #84 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #84 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #84 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((Just(stdin), stdout, stderr, ph))', _coconut_match_args, _coconut_match_kwargs)  #84 (line in Coconut source)
        _coconut_match_temp_3 = _coconut_match_args[0]  #84 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_3, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_3) == 4)):  #84 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((Just(stdin), stdout, stderr, ph))', _coconut_match_args, _coconut_match_kwargs)  #84 (line in Coconut source)
        _coconut_match_temp_4 = _coconut_match_temp_3[0]  #84 (line in Coconut source)
        _coconut_match_set_name_stdout = _coconut_match_temp_3[1]  #84 (line in Coconut source)
        _coconut_match_set_name_stderr = _coconut_match_temp_3[2]  #84 (line in Coconut source)
        _coconut_match_set_name_ph = _coconut_match_temp_3[3]  #84 (line in Coconut source)
        if not (_coconut.isinstance(_coconut_match_temp_4, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #84 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((Just(stdin), stdout, stderr, ph))', _coconut_match_args, _coconut_match_kwargs)  #84 (line in Coconut source)
        _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Just, 'Just', 1)  # type: _coconut_matched_fields  #84 (line in Coconut source)
        if _coconut_match_temp_5 is None:  #84 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((Just(stdin), stdout, stderr, ph))', _coconut_match_args, _coconut_match_kwargs, (_coconut_match_temp_4, Just, 'Just', 1, ()))  #84 (line in Coconut source)
        _coconut_match_set_name_stdin = _coconut_match_temp_5[0]  #84 (line in Coconut source)
        if _coconut_match_kwargs:  #84 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((Just(stdin), stdout, stderr, ph))', _coconut_match_args, _coconut_match_kwargs)  #84 (line in Coconut source)
        stdin = _coconut_match_set_name_stdin  #84 (line in Coconut source)
        stdout = _coconut_match_set_name_stdout  #84 (line in Coconut source)
        stderr = _coconut_match_set_name_stderr  #84 (line in Coconut source)
        ph = _coconut_match_set_name_ph  #84 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #84 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((Just(stdin), stdout, stderr, ph))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #84 (line in Coconut source)
        return _coconut_tail_call_of((seqM))(  #90 (line in Coconut source)
                _ignoring_closed(_IO.hClose(stdin)),  #89 (line in Coconut source)
                cleanupProcess((nothing, stdout, stderr, ph)))  #90 (line in Coconut source)

    @_coconut_tco  #84 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #84 (line in Coconut source)
    def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #84 (line in Coconut source)
        if TYPE_CHECKING:  #84 (line in Coconut source)
            _coconut_match_set_name_stdin = _coconut.unmatched  #84 (line in Coconut source)
            _coconut_match_set_name_stdout = _coconut.unmatched  #84 (line in Coconut source)
            _coconut_match_set_name_stderr = _coconut.unmatched  #84 (line in Coconut source)
            _coconut_match_set_name_ph = _coconut.unmatched  #84 (line in Coconut source)
            stdin = _coconut.unmatched  #84 (line in Coconut source)
            stdout = _coconut.unmatched  #84 (line in Coconut source)
            stderr = _coconut.unmatched  #84 (line in Coconut source)
            ph = _coconut.unmatched  #84 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #84 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #84 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #84 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((Just(stdin), Just(stdout), Just(stderr), ph))', _coconut_match_args, _coconut_match_kwargs)  #84 (line in Coconut source)
        _coconut_match_temp_6 = _coconut_match_args[0]  #84 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_6, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_6) == 4)):  #84 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((Just(stdin), Just(stdout), Just(stderr), ph))', _coconut_match_args, _coconut_match_kwargs)  #84 (line in Coconut source)
        _coconut_match_temp_7 = _coconut_match_temp_6[0]  #84 (line in Coconut source)
        _coconut_match_temp_8 = _coconut_match_temp_6[1]  #84 (line in Coconut source)
        _coconut_match_temp_9 = _coconut_match_temp_6[2]  #84 (line in Coconut source)
        _coconut_match_set_name_ph = _coconut_match_temp_6[3]  #84 (line in Coconut source)
        if not ((_coconut.isinstance(_coconut_match_temp_7, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))) and (_coconut.isinstance(_coconut_match_temp_8, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))) and (_coconut.isinstance(_coconut_match_temp_9, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)))):  #84 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((Just(stdin), Just(stdout), Just(stderr), ph))', _coconut_match_args, _coconut_match_kwargs)  #84 (line in Coconut source)
        _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_7, Just, 'Just', 1)  # type: _coconut_matched_fields  #84 (line in Coconut source)
        _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_8, Just, 'Just', 1)  # type: _coconut_matched_fields  #84 (line in Coconut source)
        _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_9, Just, 'Just', 1)  # type: _coconut_matched_fields  #84 (line in Coconut source)
        if not ((_coconut_match_temp_10 is not None) and (_coconut_match_temp_11 is not None) and (_coconut_match_temp_12 is not None)):  #84 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((Just(stdin), Just(stdout), Just(stderr), ph))', _coconut_match_args, _coconut_match_kwargs, (_coconut_match_temp_7, Just, 'Just', 1, ()))  #84 (line in Coconut source)
        _coconut_match_set_name_stdin = _coconut_match_temp_10[0]  #84 (line in Coconut source)
        _coconut_match_set_name_stdout = _coconut_match_temp_11[0]  #84 (line in Coconut source)
        _coconut_match_set_name_stderr = _coconut_match_temp_12[0]  #84 (line in Coconut source)
        if _coconut_match_kwargs:  #84 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((Just(stdin), Just(stdout), Just(stderr), ph))', _coconut_match_args, _coconut_match_kwargs)  #84 (line in Coconut source)
        stdin = _coconut_match_set_name_stdin  #84 (line in Coconut source)
        stdout = _coconut_match_set_name_stdout  #84 (line in Coconut source)
        stderr = _coconut_match_set_name_stderr  #84 (line in Coconut source)
        ph = _coconut_match_set_name_ph  #84 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #84 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((Just(stdin), Just(stdout), Just(stderr), ph))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #84 (line in Coconut source)
        return _coconut_tail_call_of(use)(  #93 (line in Coconut source)
                    stdin, stdout, stderr, ph)  #94 (line in Coconut source)

    return _coconut_tail_call_of(bracket)(  #84 (line in Coconut source)
        createProcess(  #85 (line in Coconut source)
            cp._replace(std_in=CreatePipe(), std_out=CreatePipe(), std_err=CreatePipe())),  #86 (line in Coconut source)
        (_coconut_lambda_1), (_coconut_lambda_2))  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_piped)  #82 (line in Coconut source)


@_coconut_tco  #100 (line in Coconut source)
def _ignoring_closed(action: IO[Unit]) -> IO[Unit]:  #100 (line in Coconut source)
    """action, unless the process has finished without reading all of its input."""  #101 (line in Coconut source)
    @_coconut_tco  #102 (line in Coconut source)
    def _coconut_lambda_3(err: OSError):  #103 (line in Coconut source)
        if is_closed(err):  #103 (line in Coconut source)
            return _coconut_tail_call_of(IO.__pure__)(())  #103 (line in Coconut source)
        return _coconut_tail_call_of(throwIO)(err)  #103 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_3, None,  #102 (line in Coconut source)
        lambda: {"OSError": lambda: OSError})  #103 (line in Coconut source)



    return _coconut_tail_call_of(catch)(  #102 (line in Coconut source)
        action, _coconut_lambda_3)  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ignoring_closed)  #100 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #107 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #107 (line in Coconut source)

@_coconut_tco  #118 (line in Coconut source)
def sourceProcessWithStreams(  #107 (line in Coconut source)
    cp: CreateProcess,  #108 (line in Coconut source)
    stdin: Source[bytes],  #109 (line in Coconut source)
    stdout: Sink[bytes, _coconut_typevar_A_0],  #110 (line in Coconut source)
    stderr: Sink[bytes, _coconut_typevar_B_0]  #111 (line in Coconut source)
    ) -> IO[(_coconut.typing.Tuple[ExitCode, _coconut_typevar_A_0, _coconut_typevar_B_0])]:  #112 (line in Coconut source)
    """
    sourceProcessWithStreams :: MonadUnliftIO m => CreateProcess -> ConduitT () ByteString m () -> ConduitT ByteString Void m a -> ConduitT ByteString Void m b -> m (ExitCode, a, b)
    -- runs a process with what stdin yields as its input, and stdout and
    --  stderr on its output, all at the same time. If one of them fails, the
    --  process is terminated.
    """  #118 (line in Coconut source)
    @_coconut_tco  #119 (line in Coconut source)
    def _coconut_where_run_0(hin: T.Any, hout: T.Any, herr: T.Any, ph: ProcessHandle) -> IO[T.Any]:  #120 (line in Coconut source)
        # (terminating it closes its ends of the pipes, so that whatever is reading from them finishes too)
        guarded = lambda conduit: (onException)(runConduit(conduit), terminateProcess(ph))  #122 (line in Coconut source)
        feed = finally_(  #123 (line in Coconut source)
            _ignoring_closed(guarded(fuse(stdin, _feeding(hin)))),  #124 (line in Coconut source)
            _ignoring_closed(_IO.hClose(hin)))  #125 (line in Coconut source)
        outputs = concurrently(  #127 (line in Coconut source)
            guarded(fuse(sourceHandle(hout), stdout)),  #128 (line in Coconut source)
            guarded(fuse(sourceHandle(herr), stderr)))  #129 (line in Coconut source)
        @_coconut_tco  #131 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #131 (line in Coconut source)
        def _coconut_lambda_4(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #131 (line in Coconut source)
            if TYPE_CHECKING:  #131 (line in Coconut source)
                _coconut_match_set_name_out = _coconut.unmatched  #131 (line in Coconut source)
                _coconut_match_set_name_err = _coconut.unmatched  #131 (line in Coconut source)
                out = _coconut.unmatched  #131 (line in Coconut source)
                err = _coconut.unmatched  #131 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #131 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #131 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #131 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, (out, err)))', _coconut_match_args, _coconut_match_kwargs)  #131 (line in Coconut source)
            _coconut_match_temp_13 = _coconut_match_args[0]  #131 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list) or _coconut.isinstance(_coconut_match_temp_13, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_13, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_13) == 2)):  #131 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, (out, err)))', _coconut_match_args, _coconut_match_kwargs)  #131 (line in Coconut source)
            _coconut_match_temp_14 = _coconut_match_temp_13[1]  #131 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list) or _coconut.isinstance(_coconut_match_temp_14, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_14, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_14) == 2)):  #131 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, (out, err)))', _coconut_match_args, _coconut_match_kwargs)  #131 (line in Coconut source)
            _coconut_match_set_name_out = _coconut_match_temp_14[0]  #131 (line in Coconut source)
            _coconut_match_set_name_err = _coconut_match_temp_14[1]  #131 (line in Coconut source)
            if _coconut_match_kwargs:  #131 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, (out, err)))', _coconut_match_args, _coconut_match_kwargs)  #131 (line in Coconut source)
            out = _coconut_match_set_name_out  #131 (line in Coconut source)
            err = _coconut_match_set_name_err  #131 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_13, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_14, _coconut.str_like_types)):  #131 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((_, (out, err)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #131 (line in Coconut source)
            return _coconut_tail_call_of(waitForProcess(ph).__fmap__)(lambda code: (code, out, err))  #132 (line in Coconut source)

        return _coconut_tail_call_of((bind))(concurrently(feed, outputs), (_coconut_lambda_4))  #131 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_run_0, None, lambda: {"T": lambda: T, "ProcessHandle": lambda: ProcessHandle, "IO": lambda: IO})  #120 (line in Coconut source)


    return _coconut_tail_call_of(_piped)(cp, _coconut_where_run_0)  #119 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(sourceProcessWithStreams)  #107 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #136 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #136 (line in Coconut source)

@_coconut_tco  #144 (line in Coconut source)
def sourceCmdWithStreams(  #136 (line in Coconut source)
    command: str,  #137 (line in Coconut source)
    stdin: Source[bytes],  #138 (line in Coconut source)
    stdout: Sink[bytes, _coconut_typevar_A_1],  #139 (line in Coconut source)
    stderr: Sink[bytes, _coconut_typevar_B_1]  #140 (line in Coconut source)
    ) -> IO[(_coconut.typing.Tuple[ExitCode, _coconut_typevar_A_1, _coconut_typevar_B_1])]:  #141 (line in Coconut source)
    """
    sourceCmdWithStreams :: MonadUnliftIO m => String -> ConduitT () ByteString m () -> ConduitT ByteString Void m a -> ConduitT ByteString Void m b -> m (ExitCode, a, b)
    """  #144 (line in Coconut source)
    return _coconut_tail_call_of(sourceProcessWithStreams)(shell(command), stdin, stdout, stderr)  #145 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sourceCmdWithStreams)  #136 (line in Coconut source)


_coconut_typevar_R_2 = _coconut.typing.TypeVar("_coconut_typevar_R_2", infer_variance=True)  #148 (line in Coconut source)

@_coconut_tco  #157 (line in Coconut source)
def withCheckedProcessCleanup(  #148 (line in Coconut source)
    cp: CreateProcess,  #149 (line in Coconut source)
    use: _coconut.typing.Callable[[(_coconut.typing.Tuple[Sink[bytes, Unit], IO[Unit]]), Source[bytes], Source[bytes]], IO[_coconut_typevar_R_2]]  #150 (line in Coconut source)
    ) -> IO[_coconut_typevar_R_2]:  #151 (line in Coconut source)
    """
    withCheckedProcessCleanup :: (InputSource stdin, OutputSink stderr, OutputSink stdout, MonadUnliftIO m) => CreateProcess -> (stdin -> stdout -> stderr -> m b) -> m b
    -- use((sink, close), stdout, stderr) while a process runs: sink writes to
    --  its stdin until close is run. Raises ProcessExitedUnsuccessfully if
    --  the process fails, and terminates it if use does.
    """  #157 (line in Coconut source)
    return _coconut_tail_call_of(_piped)(cp, lambda hin, hout, herr, ph:  #158 (line in Coconut source)
        (bind)(  #168 (line in Coconut source)
        ((onException)(  #164 (line in Coconut source)
        use(  #159 (line in Coconut source)
            (_feeding(hin), _ignoring_closed(_IO.hClose(hin))),  #160 (line in Coconut source)
            sourceHandle(hout),  #161 (line in Coconut source)
            sourceHandle(herr)),  #162 (line in Coconut source)
        terminateProcess(ph))),  #164 (line in Coconut source)
        (lambda result: ((bind)(  #165 (line in Coconut source)
        (seqM)(  #167 (line in Coconut source)
        _ignoring_closed(_IO.hClose(hin)),  #166 (line in Coconut source)
        waitForProcess(ph)),  #167 (line in Coconut source)
        _coconut_partial(_check_exit, cp, result))))))  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withCheckedProcessCleanup)  #148 (line in Coconut source)


@_coconut_tco  #172 (line in Coconut source)
def _check_exit(cp: CreateProcess, result: T.Any, code: ExitCode) -> IO[T.Any]:  #172 (line in Coconut source)
    if (isinstance)(code, ExitSuccess):  #174 (line in Coconut source)
        return _coconut_tail_call_of(pure)(result)  #173 (line in Coconut source)
    return _coconut_tail_call_of(throwIO)(ProcessExitedUnsuccessfully(cp, code))  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check_exit)  #172 (line in Coconut source)


__all__ = [  #179 (line in Coconut source)
    "ProcessExitedUnsuccessfully",  #180 (line in Coconut source)
    "sourceProcessWithConsumer",  #181 (line in Coconut source)
    "sourceCmdWithConsumer",  #182 (line in Coconut source)
    "sourceProcessWithStreams",  #183 (line in Coconut source)
    "sourceCmdWithStreams",  #184 (line in Coconut source)
    "withCheckedProcessCleanup"]  #185 (line in Coconut source)
