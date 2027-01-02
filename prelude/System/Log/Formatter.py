#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xacdad263

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/System/Log/Formatter.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
System.Log.Formatter (the hslogger package): what a handler writes for a message.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



import os as _os  #5 (line in Coconut source)
import re as _re  #6 (line in Coconut source)
if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

from prelude.base.io import IO  #9 (line in Coconut source)
from prelude.base.show import show  #10 (line in Coconut source)
from prelude.Control.Concurrent import myThreadId  #11 (line in Coconut source)
from prelude.Control.Monad import mapM  #12 (line in Coconut source)
from prelude.Data.Time.Clock import getCurrentTime  #13 (line in Coconut source)
from prelude.Data.Time.Format import defaultTimeLocale  #14 (line in Coconut source)
from prelude.Data.Time.Format import formatTime  #14 (line in Coconut source)
from prelude.Data.Time.LocalTime import getZonedTime  #15 (line in Coconut source)
from prelude.System.Log import LogRecord  #16 (line in Coconut source)

#: type LogFormatter a = a -> LogRecord -> String -> IO String
#: -- from the handler, the message with its priority, and the logger's name
if TYPE_CHECKING:  #20 (line in Coconut source)
    LogFormatter = _coconut.TypeAliasType("LogFormatter", '_coconut.typing.Callable[[T.Any, LogRecord, str], IO[str]]')  # type: _coconut.typing.TypeAlias  #20 (line in Coconut source)
else:  #20 (line in Coconut source)
    LogFormatter = _coconut_type_alias('LogFormatter', '_coconut.typing.Callable[[T.Any, LogRecord, str], IO[str]]', _coconut.globals())  #20 (line in Coconut source)



@_coconut_tco  #23 (line in Coconut source)
def nullFormatter(handler: T.Any, record: LogRecord, name: str) -> IO[str]:  #23 (line in Coconut source)
    """
    nullFormatter :: LogFormatter a
    -- only the message
    """  #27 (line in Coconut source)
    return _coconut_tail_call_of(IO)(const(record[1]))  #28 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nullFormatter)  #23 (line in Coconut source)


@_coconut_tco  #31 (line in Coconut source)
def simpleLogFormatter(format: str) -> LogFormatter:  #31 (line in Coconut source)
    """
    simpleLogFormatter :: String -> LogFormatter a
    -- simpleLogFormatter("$time $loggername $prio $msg"), where $msg, $loggername, and $prio
    -- are the message's, $tid is the thread's, $pid the process's, and $time and $utcTime
    -- are when it's written
    """  #37 (line in Coconut source)
    return _coconut_tail_call_of(tfLogFormatter)("%F %X %Z", format)  #38 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(simpleLogFormatter)  #31 (line in Coconut source)


@_coconut_tco  #41 (line in Coconut source)
def tfLogFormatter(timeFormat: str, format: str) -> LogFormatter:  #41 (line in Coconut source)
    """
    tfLogFormatter :: String -> String -> LogFormatter a
    -- simpleLogFormatter, with a format for the times, as formatTime's
    """  #45 (line in Coconut source)
    @_coconut_tco  #46 (line in Coconut source)
    def _coconut_where__formatted_0(now: IO[T.Any]) -> IO[str]:  #50 (line in Coconut source)
        return _coconut_tail_call_of(now.__fmap__)(_coconut_partial(formatTime, defaultTimeLocale, timeFormat))  #51 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where__formatted_0, None, lambda: {"IO": lambda: IO, "T": lambda: T, "str": lambda: str})  #50 (line in Coconut source)


    return _coconut_tail_call_of(varFormatter)(  #46 (line in Coconut source)
        [("time", _coconut_where__formatted_0(getZonedTime)), ("utcTime", _coconut_where__formatted_0(getCurrentTime))],  #47 (line in Coconut source)
        format)  #48 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(tfLogFormatter)  #41 (line in Coconut source)


def varFormatter(vars: T.List[(_coconut.typing.Tuple[str, IO[str]])], format: str) -> LogFormatter:  #54 (line in Coconut source)
    """
    varFormatter :: [(String, IO String)] -> String -> LogFormatter a
    -- with variables of your own, which can hide the usual ones (but there's no $time)
    """  #58 (line in Coconut source)

    @_coconut_tco  #60 (line in Coconut source)
    @_coconut_match_params('2 _coconut_match_arg_0, _coconut_match_arg_1, name')  #60 (line in Coconut source)
    def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #60 (line in Coconut source)
        if TYPE_CHECKING:  #60 (line in Coconut source)
            _coconut_match_set_name_prio = _coconut.unmatched  #60 (line in Coconut source)
            _coconut_match_set_name_msg = _coconut.unmatched  #60 (line in Coconut source)
            _coconut_match_set_name_name = _coconut.unmatched  #60 (line in Coconut source)
            prio = _coconut.unmatched  #64 (line in Coconut source)
            msg = _coconut.unmatched  #63 (line in Coconut source)
            name = _coconut.unmatched  #65 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #60 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #60 (line in Coconut source)
        if not (_coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("name" in _coconut_match_kwargs))):  #60 (line in Coconut source)
            raise _coconut_FunctionMatchError('def (_, (prio, msg), name)', _coconut_match_args, _coconut_match_kwargs)  #60 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_args[1]  #60 (line in Coconut source)
        _coconut_match_temp_1 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("name")  #60 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #60 (line in Coconut source)
            raise _coconut_FunctionMatchError('def (_, (prio, msg), name)', _coconut_match_args, _coconut_match_kwargs)  #60 (line in Coconut source)
        _coconut_match_set_name_prio = _coconut_match_temp_0[0]  #60 (line in Coconut source)
        _coconut_match_set_name_msg = _coconut_match_temp_0[1]  #60 (line in Coconut source)
        _coconut_match_set_name_name = _coconut_match_temp_1  #60 (line in Coconut source)
        if _coconut_match_kwargs:  #60 (line in Coconut source)
            raise _coconut_FunctionMatchError('def (_, (prio, msg), name)', _coconut_match_args, _coconut_match_kwargs)  #60 (line in Coconut source)
        prio = _coconut_match_set_name_prio  #60 (line in Coconut source)
        msg = _coconut_match_set_name_msg  #60 (line in Coconut source)
        name = _coconut_match_set_name_name  #60 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #60 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def (_, (prio, msg), name)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #60 (line in Coconut source)
        return _coconut_tail_call_of(replaceVarM)([  #60 (line in Coconut source)
                *vars,  #62 (line in Coconut source)
                ("msg", IO(const(msg))),  #63 (line in Coconut source)
                ("prio", IO(lambda: show(prio))),  #64 (line in Coconut source)
                ("loggername", IO(const(name))),  #65 (line in Coconut source)
                ("tid", myThreadId.__fmap__(show)),  #66 (line in Coconut source)
                ("pid", IO(lambda: str(_os.getpid())))],  #67 (line in Coconut source)
            format)  #69 (line in Coconut source)

    return _coconut_lambda_0  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(varFormatter)  #54 (line in Coconut source)


@_coconut_tco  #73 (line in Coconut source)
def replaceVarM(vars: T.List[(_coconut.typing.Tuple[str, IO[str]])], format: str) -> IO[str]:  #73 (line in Coconut source)
    """
    replaceVarM :: [(String, IO String)] -> String -> IO String
    -- a string, with what each $name in it stands for. If more than one of the names could be
    -- meant (such as $time in "$timezone"), it's the one that comes first
    """  #78 (line in Coconut source)
    _coconut_where_names_0 = "|".join([_re.escape(name) for name, _ in vars])  #80 (line in Coconut source)
    _coconut_where_actions_0 = dict(reversed(vars))  #81 (line in Coconut source)
    # (split gives the text before each name, the name, and so on)
    _coconut_where_pieces_0 = _re.split(fr"\$({_coconut_where_names_0})", format) if vars else [format,]  #83 (line in Coconut source)
    _coconut_where_parts_0 = [  #84 (line in Coconut source)
        _coconut_where_actions_0[piece] if i % 2 else IO(const(piece))  #85 (line in Coconut source)
        for i, piece in enumerate(_coconut_where_pieces_0)]  #86 (line in Coconut source)


    return _coconut_tail_call_of(mapM(ident, _coconut_where_parts_0).__fmap__)("".join)  #79 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(replaceVarM)  #73 (line in Coconut source)


__all__ = [  #90 (line in Coconut source)
    "LogFormatter",  #91 (line in Coconut source)
    "nullFormatter",  #92 (line in Coconut source)
    "simpleLogFormatter",  #93 (line in Coconut source)
    "tfLogFormatter",  #94 (line in Coconut source)
    "varFormatter"]  #95 (line in Coconut source)
