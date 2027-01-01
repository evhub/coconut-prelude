#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x396f4d6e

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../prelude-source/System/Log/Handler/Log4jXML.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
System.Log.Handler.Log4jXML (the hslogger package): messages as XML, for the
programs that show Log4j's logs.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)
from xml.sax.saxutils import escape as _escape  #7 (line in Coconut source)

from prelude.base.classes import pure  #9 (line in Coconut source)
from prelude.base.do_notation import do  #10 (line in Coconut source)
from prelude.base.io import IO  #11 (line in Coconut source)
from prelude.base.show import show  #12 (line in Coconut source)
from prelude.Control.Concurrent import myThreadId  #13 (line in Coconut source)
from prelude.Data.Time.Clock import getCurrentTime  #14 (line in Coconut source)
from prelude.Data.Time.Format import defaultTimeLocale  #15 (line in Coconut source)
from prelude.Data.Time.Format import formatTime  #15 (line in Coconut source)
from prelude.System.IO import AppendMode  #16 (line in Coconut source)
from prelude.System.IO import hClose  #16 (line in Coconut source)
from prelude.System.IO import openFile  #16 (line in Coconut source)
from prelude.System.Log import ALERT  #17 (line in Coconut source)
from prelude.System.Log import CRITICAL  #17 (line in Coconut source)
from prelude.System.Log import EMERGENCY  #17 (line in Coconut source)
from prelude.System.Log import LogRecord  #17 (line in Coconut source)
from prelude.System.Log import NOTICE  #17 (line in Coconut source)
from prelude.System.Log import Priority  #17 (line in Coconut source)
from prelude.System.Log import WARNING  #17 (line in Coconut source)
from prelude.System.Log.Handler import setFormatter  #20 (line in Coconut source)
from prelude.System.Log.Handler.Simple import GenericHandler  #21 (line in Coconut source)
from prelude.System.Log.Handler.Simple import streamHandler  #21 (line in Coconut source)


@do  #24 (line in Coconut source)
@_coconut_lazy_annotated  #25 (line in Coconut source)
async def _event(  #25 (line in Coconut source)
    show_priority: _coconut.typing.Callable[[Priority], str],  #26 (line in Coconut source)
    handler: T.Any,  #27 (line in Coconut source)
    record: LogRecord,  #28 (line in Coconut source)
    name: str  #29 (line in Coconut source)
    ) -> IO[str]:  #30 (line in Coconut source)
    now = await getCurrentTime  #31 (line in Coconut source)
    thread = await myThreadId  #32 (line in Coconut source)
    attributes = [  #33 (line in Coconut source)
        ("logger", name),  #34 (line in Coconut source)
        ("timestamp", formatTime(defaultTimeLocale, "%s", now) + _milliseconds(now)),  #35 (line in Coconut source)
        ("level", show_priority(record[0])),  #36 (line in Coconut source)
        ("thread", show(thread))]  #37 (line in Coconut source)
    shown = "".join([f' {k}="{_escape(v, _quotes)}"' for k, v in attributes])  #39 (line in Coconut source)
    # (the text can't have the end of a CDATA section)
    text = record[1].replace("]]>", "]]&lt;")  #41 (line in Coconut source)
    return pure(  #42 (line in Coconut source)
        f"<log4j:event{shown}><log4j:message><![CDATA[{text}]]></log4j:message></log4j:event>")  #43 (line in Coconut source)



_quotes = {'"': "&quot;"}  #47 (line in Coconut source)


def _milliseconds(now: T.Any) -> str:  #50 (line in Coconut source)
    return formatTime(defaultTimeLocale, "%q", now)[:3]  #50 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_milliseconds)  #50 (line in Coconut source)


@_coconut_tco  #53 (line in Coconut source)
def log4jStreamHandler(handle: T.Any, priority: Priority) -> IO[GenericHandler]:  #53 (line in Coconut source)
    """
    log4jStreamHandler :: Handle -> Priority -> IO (GenericHandler Handle)
    """  #56 (line in Coconut source)
    return _coconut_tail_call_of(streamHandler(handle, priority).__fmap__)(_coconut_complex_partial(setFormatter, {1: _coconut_partial(_event, show)}, 2, ()))  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(log4jStreamHandler)  #53 (line in Coconut source)


if TYPE_CHECKING:  #60 (line in Coconut source)
    @_coconut_tco  #60 (line in Coconut source)
    def _log4j_level(priority: Priority) -> str:  #60 (line in Coconut source)
        """The nearest of Log4j's priorities."""  #60 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, NOTICE, 'NOTICE', 0)  # type: _coconut_matched_fields  #63 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, WARNING, 'WARNING', 0)  # type: _coconut_matched_fields  #64 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, CRITICAL, 'CRITICAL', 0)  # type: _coconut_matched_fields  #65 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, ALERT, 'ALERT', 0)  # type: _coconut_matched_fields  #65 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, EMERGENCY, 'EMERGENCY', 0)  # type: _coconut_matched_fields  #66 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(NOTICE, _coconut.typing.cast(NOTICE, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #63 (line in Coconut source)
        if _coconut.is_instance(priority, _coconut_case_instance_0):  #63 (line in Coconut source)
            return "INFO"  #63 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(WARNING, _coconut.typing.cast(WARNING, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #64 (line in Coconut source)
        if _coconut.is_instance(priority, _coconut_case_instance_1):  #64 (line in Coconut source)
            return "WARN"  #64 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(CRITICAL, _coconut.typing.cast(CRITICAL, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #65 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(ALERT, _coconut.typing.cast(ALERT, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #65 (line in Coconut source)
        if (_coconut.is_instance(priority, _coconut_case_instance_2) or _coconut.is_instance(priority, _coconut_case_instance_3)):  #65 (line in Coconut source)
            return "ERROR"  #65 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(EMERGENCY, _coconut.typing.cast(EMERGENCY, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #66 (line in Coconut source)
        if _coconut.is_instance(priority, _coconut_case_instance_4):  #66 (line in Coconut source)
            return "FATAL"  #66 (line in Coconut source)
        return show(priority)  #67 (line in Coconut source)


else:  #60 (line in Coconut source)
    @_coconut_tco  #60 (line in Coconut source)
    @_coconut_match_params('0 priority', {"priority": 'Priority', "return": 'str'})  #60 (line in Coconut source)
    def _log4j_level(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #60 (line in Coconut source)
        """The nearest of Log4j's priorities."""  #60 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #60 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #60 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #60 (line in Coconut source)
        if not _coconut_match_check_0:  #63 (line in Coconut source)
            if _coconut_match_args_len == 1:  #63 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #63 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, NOTICE if TYPE_CHECKING or _coconut_type(NOTICE) is _coconut_type else _coconut_checkable(NOTICE)):  #63 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, NOTICE, 'NOTICE', 0)  # type: _coconut_matched_fields  #63 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #63 (line in Coconut source)
                        if not _coconut_match_kwargs:  #63 (line in Coconut source)
                            _coconut_match_check_0 = True  #63 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #63 (line in Coconut source)
                        _coconut_match_check_0 = None  #63 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, NOTICE, 'NOTICE', 0, ())  #63 (line in Coconut source)
            if _coconut_match_check_0:  #63 (line in Coconut source)

                return "INFO"  #63 (line in Coconut source)

        if not _coconut_match_check_0:  #64 (line in Coconut source)
            if _coconut_match_args_len == 1:  #64 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #64 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, WARNING if TYPE_CHECKING or _coconut_type(WARNING) is _coconut_type else _coconut_checkable(WARNING)):  #64 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, WARNING, 'WARNING', 0)  # type: _coconut_matched_fields  #64 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #64 (line in Coconut source)
                        if not _coconut_match_kwargs:  #64 (line in Coconut source)
                            _coconut_match_check_0 = True  #64 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #64 (line in Coconut source)
                        _coconut_match_check_0 = None  #64 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, WARNING, 'WARNING', 0, ())  #64 (line in Coconut source)
            if _coconut_match_check_0:  #64 (line in Coconut source)

                return "WARN"  #64 (line in Coconut source)

        if not _coconut_match_check_0:  #65 (line in Coconut source)
            if _coconut_match_args_len == 1:  #65 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #65 (line in Coconut source)
                if not _coconut_match_kwargs:  #65 (line in Coconut source)
                    _coconut_match_check_0 = True  #65 (line in Coconut source)
            if _coconut_match_check_0:  #65 (line in Coconut source)
                _coconut_match_check_0 = False  #65 (line in Coconut source)
                if not _coconut_match_check_0:  #65 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_4, CRITICAL if TYPE_CHECKING or _coconut_type(CRITICAL) is _coconut_type else _coconut_checkable(CRITICAL)):  #65 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, CRITICAL, 'CRITICAL', 0)  # type: _coconut_matched_fields  #65 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #65 (line in Coconut source)
                            _coconut_match_check_0 = True  #65 (line in Coconut source)

                if not _coconut_match_check_0:  #65 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_temp_4  #65 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_6, ALERT if TYPE_CHECKING or _coconut_type(ALERT) is _coconut_type else _coconut_checkable(ALERT)):  #65 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, ALERT, 'ALERT', 0)  # type: _coconut_matched_fields  #65 (line in Coconut source)
                        if _coconut_match_temp_7 is not None:  #65 (line in Coconut source)
                            _coconut_match_check_0 = True  #65 (line in Coconut source)

            if _coconut_match_check_0:  #65 (line in Coconut source)

                return "ERROR"  #65 (line in Coconut source)

        if not _coconut_match_check_0:  #66 (line in Coconut source)
            if _coconut_match_args_len == 1:  #66 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #66 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, EMERGENCY if TYPE_CHECKING or _coconut_type(EMERGENCY) is _coconut_type else _coconut_checkable(EMERGENCY)):  #66 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, EMERGENCY, 'EMERGENCY', 0)  # type: _coconut_matched_fields  #66 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #66 (line in Coconut source)
                        if not _coconut_match_kwargs:  #66 (line in Coconut source)
                            _coconut_match_check_0 = True  #66 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #66 (line in Coconut source)
                        _coconut_match_check_0 = None  #66 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_8, EMERGENCY, 'EMERGENCY', 0, ())  #66 (line in Coconut source)
            if _coconut_match_check_0:  #66 (line in Coconut source)

                return "FATAL"  #66 (line in Coconut source)

        if not _coconut_match_check_0:  #67 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("priority" in _coconut_match_kwargs)):  #67 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("priority")  #67 (line in Coconut source)
                _coconut_match_set_name_priority = _coconut_match_temp_10  #67 (line in Coconut source)
                if not _coconut_match_kwargs:  #67 (line in Coconut source)
                    _coconut_match_check_0 = True  #67 (line in Coconut source)
            if _coconut_match_check_0:  #67 (line in Coconut source)
                priority = _coconut_match_set_name_priority  #67 (line in Coconut source)

                return _coconut_tail_call_of(show)(priority)  #67 (line in Coconut source)



        if not _coconut_match_check_0:  #60 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _log4j_level', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #60 (line in Coconut source)




@_coconut_tco  #70 (line in Coconut source)
def log4jStreamHandler_(handle: T.Any, priority: Priority) -> IO[GenericHandler]:  #70 (line in Coconut source)
    """
    log4jStreamHandler' :: Handle -> Priority -> IO (GenericHandler Handle)
    -- with the names of Log4j's priorities, for programs that only know those
    """  #74 (line in Coconut source)
    return _coconut_tail_call_of(streamHandler(handle, priority).__fmap__)(_coconut_complex_partial(setFormatter, {1: _coconut_partial(_event, _log4j_level)}, 2, ()))  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(log4jStreamHandler_)  #70 (line in Coconut source)


@_coconut_tco  #78 (line in Coconut source)
def _file(  #78 (line in Coconut source)
    stream_handler: _coconut.typing.Callable[[T.Any, Priority], IO[GenericHandler]],  #79 (line in Coconut source)
    path: str,  #80 (line in Coconut source)
    priority: Priority  #81 (line in Coconut source)
    ) -> IO[GenericHandler]:  #82 (line in Coconut source)
    return _coconut_tail_call_of(openFile(path, AppendMode())  #83 (line in Coconut source)
        .__bind__(_coconut_complex_partial(stream_handler, {1: priority}, 2, ()))  #84 (line in Coconut source)
        .__fmap__)(_coconut.operator.methodcaller("_replace", closeFunc=hClose))  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_file)  #78 (line in Coconut source)


@_coconut_tco  #89 (line in Coconut source)
def log4jFileHandler(path: str, priority: Priority) -> IO[GenericHandler]:  #89 (line in Coconut source)
    """
    log4jFileHandler :: FilePath -> Priority -> IO (GenericHandler Handle)
    """  #92 (line in Coconut source)
    return _coconut_tail_call_of(_file)(log4jStreamHandler, path, priority)  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(log4jFileHandler)  #89 (line in Coconut source)


@_coconut_tco  #96 (line in Coconut source)
def log4jFileHandler_(path: str, priority: Priority) -> IO[GenericHandler]:  #96 (line in Coconut source)
    """
    log4jFileHandler' :: FilePath -> Priority -> IO (GenericHandler Handle)
    """  #99 (line in Coconut source)
    return _coconut_tail_call_of(_file)(log4jStreamHandler_, path, priority)  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(log4jFileHandler_)  #96 (line in Coconut source)


__all__ = [  #103 (line in Coconut source)
    "log4jStreamHandler", "log4jFileHandler", "log4jStreamHandler_", "log4jFileHandler_"]  #104 (line in Coconut source)
