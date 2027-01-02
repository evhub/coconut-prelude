#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa168c65a

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/System/Posix/Process/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
System.Posix.Process: making processes, waiting for them, and what belongs to
each: its group, its session, and its priority. For running a program, there's
System.Process.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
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



import os as _os  #7 (line in Coconut source)
import sys as _sys  #8 (line in Coconut source)
import time as _time  #9 (line in Coconut source)
import traceback as _traceback  #10 (line in Coconut source)
if TYPE_CHECKING:  #11 (line in Coconut source)
    import typing as T  #11 (line in Coconut source)
else:  #11 (line in Coconut source)
    try:  #11 (line in Coconut source)
        T = _coconut.typing  #11 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #11 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #11 (line in Coconut source)

from prelude.base.deriving import Ord  #13 (line in Coconut source)
from prelude.base.deriving import Read  #13 (line in Coconut source)
from prelude.base.deriving import deriving  #13 (line in Coconut source)
from prelude.base.io import IO  #14 (line in Coconut source)
from prelude.base.io import unIO  #14 (line in Coconut source)
from prelude.base.masking import _interruptible_point  #15 (line in Coconut source)
from prelude.base.types import Just  #16 (line in Coconut source)
from prelude.base.types import Maybe  #16 (line in Coconut source)
from prelude.base.types import Nothing  #16 (line in Coconut source)
from prelude.base.types import Unit  #16 (line in Coconut source)
from prelude.base.types import nothing  #16 (line in Coconut source)
from prelude.System.Exit import ExitCode  #17 (line in Coconut source)
from prelude.System.Exit import ExitFailure  #17 (line in Coconut source)
from prelude.System.Posix.Internal import flush_standard  #18 (line in Coconut source)
from prelude.System.Posix.Internal import system_call  #18 (line in Coconut source)
from prelude.System.Posix.Internal import system_call_  #18 (line in Coconut source)
from prelude.System.Posix.Process.Internals import Exited  #23 (line in Coconut source)
from prelude.System.Posix.Process.Internals import ProcessStatus  #23 (line in Coconut source)
from prelude.System.Posix.Process.Internals import Stopped  #23 (line in Coconut source)
from prelude.System.Posix.Process.Internals import Terminated  #23 (line in Coconut source)
from prelude.System.Posix.Process.Internals import decipherWaitStatus  #23 (line in Coconut source)
from prelude.Control.Exception import Unmasked  #30 (line in Coconut source)
from prelude.Control.Concurrent import _running_with_mask  #31 (line in Coconut source)


# Making processes:


def _exit_status(code: T.Any) -> int:  #37 (line in Coconut source)
    """What sys.exit(code) makes a process's exit code."""  #38 (line in Coconut source)
    if code is None:  #39 (line in Coconut source)
        return 0  #40 (line in Coconut source)
    if (_coconut.isinstance)(code, int):  #41 (line in Coconut source)
        return code & 0xFF  #42 (line in Coconut source)
    print(code, file=_sys.stderr)  #43 (line in Coconut source)
    return 1  #44 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_exit_status)  #37 (line in Coconut source)


@_coconut_tco  #47 (line in Coconut source)
def _run_child(action: T.Any) -> int:  #47 (line in Coconut source)
    """Runs a new process's action, which decides its exit code."""  #48 (line in Coconut source)
    try:  #49 (line in Coconut source)
        unIO(action)  #50 (line in Coconut source)
        return 0  #51 (line in Coconut source)
    except SystemExit as e:  #52 (line in Coconut source)
        return _coconut_tail_call_of(_exit_status)(e.code)  #53 (line in Coconut source)
    except BaseException:  #54 (line in Coconut source)
        _traceback.print_exc()  #55 (line in Coconut source)
        return 1  #56 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_child)  #47 (line in Coconut source)


def _fork(action: T.Any) -> int:  #59 (line in Coconut source)
    flush_standard()  #60 (line in Coconut source)
    pid = _os.fork()  #61 (line in Coconut source)
    if pid:  #62 (line in Coconut source)
        return pid  #63 (line in Coconut source)
    try:  #64 (line in Coconut source)
        code = _run_child(action)  #65 (line in Coconut source)
        flush_standard()  #66 (line in Coconut source)
        _os._exit(code)  #67 (line in Coconut source)
    finally:  #68 (line in Coconut source)
        # (whatever happens, the copy mustn't go on with what its parent does)
        _os._exit(1)  #70 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fork)  #59 (line in Coconut source)


@_coconut_tco  #73 (line in Coconut source)
def forkProcess(action: IO[T.Any]) -> IO[int]:  #73 (line in Coconut source)
    """
    forkProcess :: IO () -> IO ProcessID
    -- runs the action in a copy of this process, which ends with it; as in
    --  GHC, only the thread that calls forkProcess goes on there, so nothing
    --  that waits for another thread ever gets it
    """  #79 (line in Coconut source)
    return _coconut_tail_call_of(system_call)("forkProcess", _coconut_partial(_fork, action))  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forkProcess)  #73 (line in Coconut source)


@_coconut_tco  #83 (line in Coconut source)
def forkProcessWithUnmask(body: _coconut.typing.Callable[[_coconut.typing.Callable[[IO], IO]], IO[T.Any]]) -> IO[int]:  #83 (line in Coconut source)
    """
    forkProcessWithUnmask :: ((forall a . IO a -> IO a) -> IO ()) -> IO ProcessID
    """  #86 (line in Coconut source)
    return _coconut_tail_call_of(forkProcess)(body(lambda action: IO(_coconut_partial(_running_with_mask, Unmasked(), action))))  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forkProcessWithUnmask)  #83 (line in Coconut source)


if TYPE_CHECKING:  #90 (line in Coconut source)
    @_coconut_tco  #90 (line in Coconut source)
    def _execute(path: _coconut.typing.Union[str, bytes], search: bool, args: T.Any, env: Maybe) -> T.Any:  #90 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #90 (line in Coconut source)
            if search is True:  #90 (line in Coconut source)
                if _coconut.isinstance(env, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(env, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #90 (line in Coconut source)
                    pass  #90 (line in Coconut source)
                else:  #90 (line in Coconut source)
                    _coconut.match_must_be_total(env)  #90 (line in Coconut source)
            elif search is False:  #90 (line in Coconut source)
                _coconut.match_unhandled(search)  #90 (line in Coconut source)
                if _coconut.isinstance(env, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(env, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #90 (line in Coconut source)
                    pass  #90 (line in Coconut source)
                else:  #90 (line in Coconut source)
                    _coconut.match_must_be_total(env)  #90 (line in Coconut source)
            else:  #90 (line in Coconut source)
                _coconut.match_must_be_total(search)  #90 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #92 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #93 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #94 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #95 (line in Coconut source)
        if _coconut.isinstance(search, _coconut.bool) and search is True and _coconut.isinstance(env, Just):  #92 (line in Coconut source)
            _coconut_case_env_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(env))[0]  #92 (line in Coconut source)
            return _os.execvpe(path, args, dict(_coconut_case_env_0))  #92 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #93 (line in Coconut source)
        if _coconut.isinstance(search, _coconut.bool) and search is True and _coconut.is_instance(env, _coconut_case_instance_0):  #93 (line in Coconut source)
            return _os.execvp(path, args)  #93 (line in Coconut source)
        if _coconut.isinstance(search, _coconut.bool) and search is False and _coconut.isinstance(env, Just):  #94 (line in Coconut source)
            _coconut_case_env_1 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(env))[0]  #94 (line in Coconut source)
            return _os.execve(path, args, dict(_coconut_case_env_1))  #94 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #95 (line in Coconut source)
        if _coconut.isinstance(search, _coconut.bool) and search is False and _coconut.is_instance(env, _coconut_case_instance_1):  #95 (line in Coconut source)
            return _os.execv(path, args)  #95 (line in Coconut source)


        raise _coconut.NotImplementedError  #90 (line in Coconut source)
else:  #90 (line in Coconut source)
    @_coconut_tco  #90 (line in Coconut source)
    @_coconut_match_params('4 path, search, args, env', {"path": '_coconut.typing.Union[str, bytes]', "search": 'bool', "args": 'T.Any', "env": 'Maybe', "return": 'T.Any'})  #90 (line in Coconut source)
    def _execute(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #90 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #90 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #90 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #90 (line in Coconut source)
        if not TYPE_CHECKING:  #90 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_temp_1 = _coconut_sentinel  #90 (line in Coconut source)
        if not _coconut_match_check_0:  #92 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("path" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #92 (line in Coconut source)
                if _coconut_match_args[1] is True:  #92 (line in Coconut source)
                    _coconut_match_set_name_path = _coconut_match_args[0]  #92 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[2]  #92 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[3]  #92 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #92 (line in Coconut source)
                        _coconut_match_temp_0 = _coconut_match_fields(_coconut_match_temp_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #92 (line in Coconut source)
                        if _coconut_match_temp_0 is not None:  #92 (line in Coconut source)
                            _coconut_match_set_name_env = _coconut_match_temp_0[0]  #92 (line in Coconut source)
                            if not _coconut_match_kwargs:  #92 (line in Coconut source)
                                _coconut_match_check_0 = True  #92 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_0 is None:  #92 (line in Coconut source)
                            _coconut_match_check_0 = None  #92 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_2, Just, 'Just', 1, ())  #92 (line in Coconut source)
            if _coconut_match_check_0:  #92 (line in Coconut source)
                path = _coconut_match_set_name_path  #92 (line in Coconut source)
                args = _coconut_match_set_name_args  #92 (line in Coconut source)
                env = _coconut_match_set_name_env  #92 (line in Coconut source)

                return _coconut_tail_call_of(_os.execvpe)(path, args, dict(env))  #92 (line in Coconut source)

        if not _coconut_match_check_0:  #93 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("path" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #93 (line in Coconut source)
                if _coconut_match_args[1] is True:  #93 (line in Coconut source)
                    _coconut_match_set_name_path = _coconut_match_args[0]  #93 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[2]  #93 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[3]  #93 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_3, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #93 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_3, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #93 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #93 (line in Coconut source)
                            if not _coconut_match_kwargs:  #93 (line in Coconut source)
                                _coconut_match_check_0 = True  #93 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #93 (line in Coconut source)
                            _coconut_match_check_0 = None  #93 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_3, Nothing, 'Nothing', 0, ())  #93 (line in Coconut source)
            if _coconut_match_check_0:  #93 (line in Coconut source)
                path = _coconut_match_set_name_path  #93 (line in Coconut source)
                args = _coconut_match_set_name_args  #93 (line in Coconut source)

                return _coconut_tail_call_of(_os.execvp)(path, args)  #93 (line in Coconut source)

        if not _coconut_match_check_0:  #94 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("path" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #94 (line in Coconut source)
                if _coconut_match_args[1] is False:  #94 (line in Coconut source)
                    _coconut_match_set_name_path = _coconut_match_args[0]  #94 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[2]  #94 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[3]  #94 (line in Coconut source)
                    if (not TYPE_CHECKING and _coconut_match_temp_0 is _coconut_match_temp_4 or _coconut.isinstance(_coconut_match_temp_4, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #94 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Just, 'Just', 1) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_match_temp_4 else _coconut_match_temp_4  # type: _coconut_matched_fields  #94 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #94 (line in Coconut source)
                            _coconut_match_set_name_env = _coconut_match_temp_5[0]  #94 (line in Coconut source)
                            if not _coconut_match_kwargs:  #94 (line in Coconut source)
                                _coconut_match_check_0 = True  #94 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #94 (line in Coconut source)
                            _coconut_match_check_0 = None  #94 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_4, Just, 'Just', 1, ())  #94 (line in Coconut source)
            if _coconut_match_check_0:  #94 (line in Coconut source)
                path = _coconut_match_set_name_path  #94 (line in Coconut source)
                args = _coconut_match_set_name_args  #94 (line in Coconut source)
                env = _coconut_match_set_name_env  #94 (line in Coconut source)

                return _coconut_tail_call_of(_os.execve)(path, args, dict(env))  #94 (line in Coconut source)

        if not _coconut_match_check_0:  #95 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("path" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #95 (line in Coconut source)
                if _coconut_match_args[1] is False:  #95 (line in Coconut source)
                    _coconut_match_set_name_path = _coconut_match_args[0]  #95 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[2]  #95 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[3]  #95 (line in Coconut source)
                    if (not TYPE_CHECKING and _coconut_match_temp_1 is _coconut_match_temp_6 or _coconut.isinstance(_coconut_match_temp_6, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing))):  #95 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, Nothing, 'Nothing', 0) if TYPE_CHECKING or _coconut_match_temp_1 is not _coconut_match_temp_6 else _coconut_match_temp_6  # type: _coconut_matched_fields  #95 (line in Coconut source)
                        if _coconut_match_temp_7 is not None:  #95 (line in Coconut source)
                            if not _coconut_match_kwargs:  #95 (line in Coconut source)
                                _coconut_match_check_0 = True  #95 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #95 (line in Coconut source)
                            _coconut_match_check_0 = None  #95 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_6, Nothing, 'Nothing', 0, ())  #95 (line in Coconut source)
            if _coconut_match_check_0:  #95 (line in Coconut source)
                path = _coconut_match_set_name_path  #95 (line in Coconut source)
                args = _coconut_match_set_name_args  #95 (line in Coconut source)

                return _coconut_tail_call_of(_os.execv)(path, args)  #95 (line in Coconut source)



        if not _coconut_match_check_0:  #90 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _execute', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #90 (line in Coconut source)




def _flush_and_execute(path: T.Any, search: bool, args: _coconut.typing.Iterable[T.Any], env: Maybe) -> T.Any:  #98 (line in Coconut source)
    flush_standard()  #99 (line in Coconut source)
    try:  #100 (line in Coconut source)
        return _execute(path, search, [_os.path.basename(path), *args], env)  #101 (line in Coconut source)
    except OSError as e:  #102 (line in Coconut source)
        e.filename = path  # NOQA (Python doesn't say, if it has looked in PATH)  #103 (line in Coconut source)
        raise  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_flush_and_execute)  #98 (line in Coconut source)


@_coconut_tco  #107 (line in Coconut source)
def executeFile(  #107 (line in Coconut source)
    path: _coconut.typing.Union[str, bytes],  #108 (line in Coconut source)
    search: bool,  #109 (line in Coconut source)
    args: _coconut.typing.Iterable[T.Any],  #110 (line in Coconut source)
    env: Maybe[_coconut.typing.Iterable[T.Any]]  #111 (line in Coconut source)
    ) -> IO[T.Any]:  #112 (line in Coconut source)
    """
    executeFile :: FilePath -> Bool -> [String] -> Maybe [(String, String)] -> IO a
    -- makes this process run another program, which is looked for in PATH if
    --  search is True; file descriptors stay open there, if they aren't
    --  closed on exec
    """  #118 (line in Coconut source)
    return _coconut_tail_call_of(system_call)("executeFile", lambda: _flush_and_execute(path, search, args, env))  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(executeFile)  #107 (line in Coconut source)


@_coconut_tco  #122 (line in Coconut source)
def exitImmediately(code: ExitCode) -> IO[T.Any]:  #122 (line in Coconut source)
    """
    exitImmediately :: ExitCode -> IO a
    -- ends the process at once: nothing is cleaned up, or flushed
    """  #126 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _os._exit(code.code if (isinstance)(code, ExitFailure) else 0))  #127 (line in Coconut source)


# Waiting for them:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(exitImmediately)  #122 (line in Coconut source)


@_coconut_tco  #133 (line in Coconut source)
def _waited(pid: int, flags: int, pause: float) -> (_coconut.typing.Tuple[int, int]):  #133 (line in Coconut source)
    """waitpid, as an interruptible operation."""  #134 (line in Coconut source)
    while True:  #133 (line in Coconut source)
        found = _os.waitpid(pid, flags | _os.WNOHANG)  #135 (line in Coconut source)
        if found[0]:  #136 (line in Coconut source)
            return found  #137 (line in Coconut source)
        _interruptible_point()  #138 (line in Coconut source)
        _time.sleep(pause)  #139 (line in Coconut source)
        try:  #140 (line in Coconut source)
            _coconut_tre_check_0 = _waited is _coconut_recursive_func_0  #140 (line in Coconut source)
        except _coconut.NameError:  #140 (line in Coconut source)
            _coconut_tre_check_0 = False  #140 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #140 (line in Coconut source)
            (pid, flags, pause,) = (pid, flags, min(0.01, pause * 2),)  #140 (line in Coconut source)
            continue  #140 (line in Coconut source)
        else:  #140 (line in Coconut source)
            return _coconut_tail_call_of(_waited)(pid, flags, min(0.01, pause * 2))  #140 (line in Coconut source)
        return None  #133 (line in Coconut source)


_coconut_recursive_func_0 = _waited  #133 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_waited)  #133 (line in Coconut source)


@_coconut_tco  #143 (line in Coconut source)
def _wait(  #143 (line in Coconut source)
    block: bool,  #144 (line in Coconut source)
    stopped: bool,  #145 (line in Coconut source)
    pid: int  #146 (line in Coconut source)
    ) -> Maybe[(_coconut.typing.Tuple[int, ProcessStatus])]:  #147 (line in Coconut source)
    _coconut_where_flags_0 = _os.WUNTRACED if stopped else 0  #150 (line in Coconut source)
    _coconut_where_found_0, _coconut_where_status_0 = (  #151 (line in Coconut source)
        _waited(pid, _coconut_where_flags_0, 0.0005) if block else _os.waitpid(pid, _coconut_where_flags_0 | _os.WNOHANG))  #152 (line in Coconut source)


    if _coconut_where_found_0:  #148 (line in Coconut source)
        return _coconut_tail_call_of(Just)((_coconut_where_found_0, decipherWaitStatus(_coconut_where_status_0)))  #148 (line in Coconut source)
    return nothing  #148 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_wait)  #143 (line in Coconut source)


@_coconut_tco  #156 (line in Coconut source)
def getProcessStatus(block: bool, stopped: bool, pid: int) -> IO[Maybe[ProcessStatus]]:  #156 (line in Coconut source)
    """
    getProcessStatus :: Bool -> Bool -> ProcessID -> IO (Maybe ProcessStatus)
    -- how a child ended, or if stopped is True, that it stopped; if block is
    --  False, it's Nothing if neither has happened yet
    """  #161 (line in Coconut source)
    return _coconut_tail_call_of(system_call)(  #162 (line in Coconut source)
        "getProcessStatus", lambda: _wait(block, stopped, pid).__fmap__(_coconut.operator.itemgetter((1))))  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getProcessStatus)  #156 (line in Coconut source)


@_coconut_tco  #167 (line in Coconut source)
def getGroupProcessStatus(  #167 (line in Coconut source)
    block: bool,  #168 (line in Coconut source)
    stopped: bool,  #169 (line in Coconut source)
    pgid: int  #170 (line in Coconut source)
    ) -> IO[Maybe[(_coconut.typing.Tuple[int, ProcessStatus])]]:  #171 (line in Coconut source)
    """
    getGroupProcessStatus :: Bool -> Bool -> ProcessGroupID
                          -> IO (Maybe (ProcessID, ProcessStatus))
    -- any child of a process group
    """  #176 (line in Coconut source)
    return _coconut_tail_call_of(system_call)("getGroupProcessStatus", lambda: _wait(block, stopped, -pgid))  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getGroupProcessStatus)  #167 (line in Coconut source)


@_coconut_tco  #180 (line in Coconut source)
def getAnyProcessStatus(  #180 (line in Coconut source)
    block: bool,  #181 (line in Coconut source)
    stopped: bool  #182 (line in Coconut source)
    ) -> IO[Maybe[(_coconut.typing.Tuple[int, ProcessStatus])]]:  #183 (line in Coconut source)
    """
    getAnyProcessStatus :: Bool -> Bool -> IO (Maybe (ProcessID, ProcessStatus))
    """  #186 (line in Coconut source)
    return _coconut_tail_call_of(system_call)("getAnyProcessStatus", lambda: _wait(block, stopped, -1))  #187 (line in Coconut source)


# Processes, groups, and sessions:

#: getProcessID :: IO ProcessID
if not TYPE_CHECKING: _coconut_lazy_annotate_def(getAnyProcessStatus)  #180 (line in Coconut source)


getProcessID: IO[int] = system_call("getProcessID", lambda: _os.getpid())  #193 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #193 (line in Coconut source)

#: getParentProcessID :: IO ProcessID
getParentProcessID: IO[int] = system_call("getParentProcessID", lambda: _os.getppid())  #196 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #196 (line in Coconut source)

#: getProcessGroupID :: IO ProcessGroupID
getProcessGroupID: IO[int] = system_call("getProcessGroupID", lambda: _os.getpgrp())  #199 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #199 (line in Coconut source)


@_coconut_tco  #202 (line in Coconut source)
def getProcessGroupIDOf(pid: int) -> IO[int]:  #202 (line in Coconut source)
    """
    getProcessGroupIDOf :: ProcessID -> IO ProcessGroupID
    """  #205 (line in Coconut source)
    return _coconut_tail_call_of(system_call)("getProcessGroupIDOf", lambda: _os.getpgid(pid))  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getProcessGroupIDOf)  #202 (line in Coconut source)


@_coconut_tco  #209 (line in Coconut source)
def createProcessGroupFor(pid: int) -> IO[int]:  #209 (line in Coconut source)
    """
    createProcessGroupFor :: ProcessID -> IO ProcessGroupID
    -- makes a process the leader of a new group, whose id is the process's
    """  #213 (line in Coconut source)
    return _coconut_tail_call_of(system_call)("createProcessGroupFor", lambda: (pid if (__coconut_none_coalesce_0__ := _os.setpgid(pid, 0)) is None else __coconut_none_coalesce_0__))  #214 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(createProcessGroupFor)  #209 (line in Coconut source)


@_coconut_tco  #217 (line in Coconut source)
def joinProcessGroup(pgid: int) -> IO[Unit]:  #217 (line in Coconut source)
    """
    joinProcessGroup :: ProcessGroupID -> IO ()
    """  #220 (line in Coconut source)
    return _coconut_tail_call_of(system_call_)("joinProcessGroup", lambda: _os.setpgid(0, pgid))  #221 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(joinProcessGroup)  #217 (line in Coconut source)


@_coconut_tco  #224 (line in Coconut source)
def setProcessGroupIDOf(pid: int, pgid: int) -> IO[Unit]:  #224 (line in Coconut source)
    """
    setProcessGroupIDOf :: ProcessID -> ProcessGroupID -> IO ()
    """  #227 (line in Coconut source)
    return _coconut_tail_call_of(system_call_)("setProcessGroupIDOf", lambda: _os.setpgid(pid, pgid))  #228 (line in Coconut source)


#: createSession :: IO ProcessGroupID
#: -- makes the process the leader of a new session, without a terminal
if not TYPE_CHECKING: _coconut_lazy_annotate_def(setProcessGroupIDOf)  #224 (line in Coconut source)


createSession: IO[int] = system_call("createSession", lambda: (_os.getpid() if (__coconut_none_coalesce_1__ := _os.setsid()) is None else __coconut_none_coalesce_1__))  #233 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #233 (line in Coconut source)


# Times and priorities:


@deriving(Ord, Read)  #239 (line in Coconut source)
class ProcessTimes(_coconut.NamedTuple("ProcessTimes", [("elapsedTime", 'int'), ("userTime", 'int'), ("systemTime", 'int'), ("childUserTime", 'int'), ("childSystemTime", 'int')])):  #240 (line in Coconut source)
    """
    data ProcessTimes = ProcessTimes { elapsedTime, userTime, systemTime,
        childUserTime, childSystemTime :: ClockTick }
    """  #250 (line in Coconut source)
    __slots__ = ()  #240 (line in Coconut source)
    _coconut_is_data = True  #240 (line in Coconut source)
    __match_args__ = ('elapsedTime', 'userTime', 'systemTime', 'childUserTime', 'childSystemTime')  #240 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #240 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #240 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #240 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #240 (line in Coconut source)
    def __eq__(self, other):  #240 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #240 (line in Coconut source)
    def __hash__(self):  #240 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #240 (line in Coconut source)
    if not TYPE_CHECKING:  #240 (line in Coconut source)
        elapsedTime: int  #240 (line in Coconut source)
        userTime: int  #240 (line in Coconut source)
        systemTime: int  #240 (line in Coconut source)
        childUserTime: int  #240 (line in Coconut source)
        childSystemTime: int  #240 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #240 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #240 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #240 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #240 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #240 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (elapsedTime, userTime, systemTime, childUserTime, childSystemTime,) = _coconut.data_field_getters(5)  #240 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #240 (line in Coconut source)
    __record_syntax__ = True  #251 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('elapsedTime', 'userTime', 'systemTime', 'childUserTime', 'childSystemTime'))  #251 (line in Coconut source)

@_coconut_tco  #254 (line in Coconut source)
def _process_times() -> ProcessTimes:  #254 (line in Coconut source)
    _coconut_where_ticks_0 = _os.sysconf("SC_CLK_TCK")  #266 (line in Coconut source)
    _coconut_where_times_0 = _os.times()  #267 (line in Coconut source)


    #: getProcessTimes :: IO ProcessTimes
    #: -- the time since some point in the past, and how much of it the process
    #: --  and its children used, in ticks (getSysVar(ClockTick()) in a second)
    return _coconut_tail_call_of(ProcessTimes)(*map(  #255 (line in Coconut source)
            lambda t: round(t * _coconut_where_ticks_0),  #256 (line in Coconut source)
                (_coconut_where_times_0.elapsed,  #258 (line in Coconut source)
                _coconut_where_times_0.user,  #259 (line in Coconut source)
                _coconut_where_times_0.system,  #260 (line in Coconut source)
                _coconut_where_times_0.children_user,  #261 (line in Coconut source)
                _coconut_where_times_0.children_system)))  #262 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_process_times)  #254 (line in Coconut source)


getProcessTimes: IO[ProcessTimes] = system_call("getProcessTimes", _process_times)  #273 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #273 (line in Coconut source)

#: clocksPerSec :: ClockTick
#: -- C's CLOCKS_PER_SEC, which isn't what getProcessTimes counts in
clocksPerSec: int = 1000000  #277 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #277 (line in Coconut source)


@_coconut_tco  #280 (line in Coconut source)
def nice(offset: int) -> IO[Unit]:  #280 (line in Coconut source)
    """
    nice :: Int -> IO ()
    -- lowers this process's priority by offset
    """  #284 (line in Coconut source)
    return _coconut_tail_call_of(system_call_)("nice", lambda: _os.nice(offset))  #285 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nice)  #280 (line in Coconut source)


@_coconut_tco  #288 (line in Coconut source)
def getProcessPriority(pid: int) -> IO[int]:  #288 (line in Coconut source)
    """
    getProcessPriority :: ProcessID -> IO Int
    """  #291 (line in Coconut source)
    return _coconut_tail_call_of(system_call)("getProcessPriority", lambda: _os.getpriority(_os.PRIO_PROCESS, pid))  #292 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getProcessPriority)  #288 (line in Coconut source)


@_coconut_tco  #295 (line in Coconut source)
def getProcessGroupPriority(pgid: int) -> IO[int]:  #295 (line in Coconut source)
    """
    getProcessGroupPriority :: ProcessGroupID -> IO Int
    """  #298 (line in Coconut source)
    return _coconut_tail_call_of(system_call)("getProcessGroupPriority", lambda: _os.getpriority(_os.PRIO_PGRP, pgid))  #299 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getProcessGroupPriority)  #295 (line in Coconut source)


@_coconut_tco  #302 (line in Coconut source)
def getUserPriority(uid: int) -> IO[int]:  #302 (line in Coconut source)
    """
    getUserPriority :: UserID -> IO Int
    """  #305 (line in Coconut source)
    return _coconut_tail_call_of(system_call)("getUserPriority", lambda: _os.getpriority(_os.PRIO_USER, uid))  #306 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getUserPriority)  #302 (line in Coconut source)


@_coconut_tco  #309 (line in Coconut source)
def setProcessPriority(pid: int, priority: int) -> IO[Unit]:  #309 (line in Coconut source)
    """
    setProcessPriority :: ProcessID -> Int -> IO ()
    """  #312 (line in Coconut source)
    return _coconut_tail_call_of(system_call_)(  #313 (line in Coconut source)
        "setProcessPriority", lambda: _os.setpriority(_os.PRIO_PROCESS, pid, priority))  #314 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setProcessPriority)  #309 (line in Coconut source)


@_coconut_tco  #318 (line in Coconut source)
def setProcessGroupPriority(pgid: int, priority: int) -> IO[Unit]:  #318 (line in Coconut source)
    """
    setProcessGroupPriority :: ProcessGroupID -> Int -> IO ()
    """  #321 (line in Coconut source)
    return _coconut_tail_call_of(system_call_)(  #322 (line in Coconut source)
        "setProcessGroupPriority", lambda: _os.setpriority(_os.PRIO_PGRP, pgid, priority))  #323 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setProcessGroupPriority)  #318 (line in Coconut source)


@_coconut_tco  #327 (line in Coconut source)
def setUserPriority(uid: int, priority: int) -> IO[Unit]:  #327 (line in Coconut source)
    """
    setUserPriority :: UserID -> Int -> IO ()
    """  #330 (line in Coconut source)
    return _coconut_tail_call_of(system_call_)("setUserPriority", lambda: _os.setpriority(_os.PRIO_USER, uid, priority))  #331 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setUserPriority)  #327 (line in Coconut source)


__all__ = [  #334 (line in Coconut source)
    "ProcessStatus",  #335 (line in Coconut source)
    "Exited",  #336 (line in Coconut source)
    "Stopped",  #337 (line in Coconut source)
    "Terminated",  #338 (line in Coconut source)
    "clocksPerSec",  #339 (line in Coconut source)
    "createProcessGroupFor",  #340 (line in Coconut source)
    "createSession",  #341 (line in Coconut source)
    "executeFile",  #342 (line in Coconut source)
    "exitImmediately",  #343 (line in Coconut source)
    "forkProcess",  #344 (line in Coconut source)
    "forkProcessWithUnmask",  #345 (line in Coconut source)
    "getAnyProcessStatus",  #346 (line in Coconut source)
    "getGroupProcessStatus",  #347 (line in Coconut source)
    "getParentProcessID",  #348 (line in Coconut source)
    "getProcessGroupID",  #349 (line in Coconut source)
    "getProcessGroupIDOf",  #350 (line in Coconut source)
    "getProcessGroupPriority",  #351 (line in Coconut source)
    "getProcessID",  #352 (line in Coconut source)
    "getProcessPriority",  #353 (line in Coconut source)
    "getProcessStatus",  #354 (line in Coconut source)
    "getProcessTimes",  #355 (line in Coconut source)
    "getUserPriority",  #356 (line in Coconut source)
    "joinProcessGroup",  #357 (line in Coconut source)
    "nice",  #358 (line in Coconut source)
    "ProcessTimes",  #359 (line in Coconut source)
    "setProcessGroupIDOf",  #360 (line in Coconut source)
    "setProcessGroupPriority",  #361 (line in Coconut source)
    "setProcessPriority",  #362 (line in Coconut source)
    "setUserPriority"]  #363 (line in Coconut source)
