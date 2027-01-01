#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb8cdafcf

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Foreign/JavaScript/CallBuffer.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Foreign.JavaScript.CallBuffer (the threepenny-gui package): code that a browser
doesn't have to run right away is sent together, which is much faster.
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.io import IO  #8 (line in Coconut source)
from prelude.base.types import Unit  #9 (line in Coconut source)
from prelude.Control.Concurrent.MVar import withMVar  #10 (line in Coconut source)
from prelude.Control.Concurrent.STM.TQueue import flushTQueue  #11 (line in Coconut source)
from prelude.Control.Concurrent.STM.TQueue import writeTQueue  #11 (line in Coconut source)
from prelude.Control.Concurrent.STM.TVar import readTVar  #12 (line in Coconut source)
from prelude.Control.Concurrent.STM.TVar import writeTVar  #12 (line in Coconut source)
from prelude.Control.Monad.STM import atomically  #13 (line in Coconut source)
from prelude.Control.Monad.STM import STM  #13 (line in Coconut source)
from prelude.Foreign.JavaScript.Types import CallBufferMode  #14 (line in Coconut source)
from prelude.Foreign.JavaScript.Types import NoBuffering  #14 (line in Coconut source)
from prelude.Foreign.JavaScript.Types import Window  #14 (line in Coconut source)


@_coconut_tco  #17 (line in Coconut source)
def setCallBufferMode(window: Window, mode: CallBufferMode) -> IO[Unit]:  #17 (line in Coconut source)
    """
    setCallBufferMode :: Window -> CallBufferMode -> IO ()
    """  #20 (line in Coconut source)
    return _coconut_tail_call_of(flushCallBufferWithAtomic)(window, writeTVar(window.wCallBufferMode, mode))  #21 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setCallBufferMode)  #17 (line in Coconut source)


@_coconut_tco  #24 (line in Coconut source)
def getCallBufferMode(window: Window) -> IO[CallBufferMode]:  #24 (line in Coconut source)
    """
    getCallBufferMode :: Window -> IO CallBufferMode
    """  #27 (line in Coconut source)
    return _coconut_tail_call_of(atomically)(readTVar(window.wCallBufferMode))  #28 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getCallBufferMode)  #24 (line in Coconut source)


@_coconut_tco  #31 (line in Coconut source)
def flushCallBuffer(window: Window) -> IO[Unit]:  #31 (line in Coconut source)
    """
    flushCallBuffer :: Window -> IO ()
    -- send what's waiting
    """  #35 (line in Coconut source)
    return _coconut_tail_call_of(flushCallBufferWithAtomic)(window, STM.__pure__(()))  #36 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(flushCallBuffer)  #31 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #39 (line in Coconut source)

@_coconut_tco  #42 (line in Coconut source)
def flushCallBufferWithAtomic(window: Window, action: STM[_coconut_typevar_A_0]) -> IO[_coconut_typevar_A_0]:  #39 (line in Coconut source)
    """
    flushCallBufferWithAtomic :: Window -> STM a -> IO a
    """  #42 (line in Coconut source)
    return _coconut_tail_call_of(withMVar(window.wFlushing, lambda _: _flush(window)).__bind__)(lambda _: atomically(action))  #43 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(flushCallBufferWithAtomic)  #39 (line in Coconut source)


@_coconut_tco  #46 (line in Coconut source)
def _flush(window: Window) -> IO[T.Any]:  #46 (line in Coconut source)
    # Whatever used these is in the buffer already, or was sent, so they can be let go of after that:
    return _coconut_tail_call_of(IO(lambda: _taken(window.wUnused)).__bind__)(lambda unused: (  #48 (line in Coconut source)
        atomically(flushTQueue(window.wCallBuffer)).__bind__(  #49 (line in Coconut source)
            lambda waiting: _run(window, [*waiting, *map(_freeing, unused)]))))  #50 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_flush)  #46 (line in Coconut source)


def _taken(unused: T.Any) -> _coconut.typing.Sequence[str]:  #55 (line in Coconut source)
    return [unused.popleft() for _ in range(len(unused))]  #55 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_taken)  #55 (line in Coconut source)


def _freeing(coupon: str) -> str:  #58 (line in Coconut source)
    return f"Haskell.freeStablePtr('{coupon}')"  #58 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_freeing)  #58 (line in Coconut source)


if TYPE_CHECKING:  #61 (line in Coconut source)
    @_coconut_tco  #61 (line in Coconut source)
    def _run(window: Window, code: _coconut.typing.Sequence[str]) -> IO[T.Any]:  #61 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((code,)))  #63 (line in Coconut source)
        if _coconut.isinstance(code, _coconut.abc.Sequence) and not _coconut.isinstance(code, (_coconut.str, _coconut.bytes)) and _coconut.len(code) == 0:  #63 (line in Coconut source)
            return IO.__pure__(())  #63 (line in Coconut source)
        return window.runEval(";".join(code))  #64 (line in Coconut source)


else:  #61 (line in Coconut source)
    @_coconut_tco  #61 (line in Coconut source)
    @_coconut_match_params('0 window, code', {"window": 'Window', "code": '_coconut.typing.Sequence[str]', "return": 'IO[T.Any]'})  #61 (line in Coconut source)
    def _run(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #61 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #61 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #61 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #61 (line in Coconut source)
        if not _coconut_match_check_0:  #63 (line in Coconut source)
            if _coconut_match_args_len == 2:  #63 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[1]  #63 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 0):  #63 (line in Coconut source)
                    if not _coconut_match_kwargs:  #63 (line in Coconut source)
                        _coconut_match_check_0 = True  #63 (line in Coconut source)
            if _coconut_match_check_0:  #63 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #63 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, [])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #63 (line in Coconut source)

                return _coconut_tail_call_of(IO.__pure__)(())  #63 (line in Coconut source)

        if not _coconut_match_check_0:  #64 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("window" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("code" in _coconut_match_kwargs)):  #64 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("window")  #64 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("code")  #64 (line in Coconut source)
                _coconut_match_set_name_window = _coconut_match_temp_1  #64 (line in Coconut source)
                _coconut_match_set_name_code = _coconut_match_temp_2  #64 (line in Coconut source)
                if not _coconut_match_kwargs:  #64 (line in Coconut source)
                    _coconut_match_check_0 = True  #64 (line in Coconut source)
            if _coconut_match_check_0:  #64 (line in Coconut source)
                window = _coconut_match_set_name_window  #64 (line in Coconut source)
                code = _coconut_match_set_name_code  #64 (line in Coconut source)

                return _coconut_tail_call_of(window.runEval)(";".join(code))  #64 (line in Coconut source)



        if _coconut_match_check_0 is False:  #61 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _run', _coconut_match_args, _coconut_match_kwargs)  #61 (line in Coconut source)




@_coconut_tco  #67 (line in Coconut source)
def bufferRunEval(window: Window, code: str) -> IO[Unit]:  #67 (line in Coconut source)
    """
    bufferRunEval :: Window -> String -> IO ()
    -- run code at some point, after everything that was given to this before
    """  #71 (line in Coconut source)
    return _coconut_tail_call_of(getCallBufferMode(window).__bind__)(lambda mode: (  #72 (line in Coconut source)
        window.runEval(code) if (isinstance)(mode, NoBuffering)  #73 (line in Coconut source)
        else atomically(writeTQueue(window.wCallBuffer, code))))  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bufferRunEval)  #67 (line in Coconut source)


__all__ = [  #78 (line in Coconut source)
    "setCallBufferMode",  #79 (line in Coconut source)
    "getCallBufferMode",  #80 (line in Coconut source)
    "flushCallBuffer",  #81 (line in Coconut source)
    "flushCallBufferWithAtomic",  #82 (line in Coconut source)
    "bufferRunEval"]  #83 (line in Coconut source)
