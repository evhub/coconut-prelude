#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x8cacccb9

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/System/Log/FastLogger/LogStr.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
System.Log.FastLogger.LogStr: log messages, which are strings of bytes that
know their length and that (<>) puts together in constant time.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.builder import Rope  #8 (line in Coconut source)
from prelude.base.builder import _Append  #8 (line in Coconut source)
from prelude.base.classes import noInstance  #9 (line in Coconut source)
from prelude.base.instances import defines  #10 (line in Coconut source)
from prelude.base.instances import method  #10 (line in Coconut source)
from prelude.base.show import show  #11 (line in Coconut source)
from prelude.Data.ByteString.Builder import Builder  #12 (line in Coconut source)


class LogStr(Rope):  #15 (line in Coconut source)
    """
    data LogStr
    -- what's added to one with (<>) can be anything that toLogStr takes
    """  #19 (line in Coconut source)
    __slots__ = ("_length",)  #20 (line in Coconut source)
    _empty = b""  #21 (line in Coconut source)

    def __init__(self, piece: T.Any, length: _coconut.typing.Optional[int]=None) -> None:  #23 (line in Coconut source)
        super().__init__(piece)  #24 (line in Coconut source)
        self._length = len(piece) if length is None else length  # NOQA (initialization)  #25 (line in Coconut source)


    def __mappend__(self, other: T.Any) -> LogStr:  #27 (line in Coconut source)
        _coconut_where_added_0 = toLogStr(other)  #29 (line in Coconut source)

        return LogStr(_Append(self._piece, _coconut_where_added_0._piece), self._length + _coconut_where_added_0._length)  #28 (line in Coconut source)


    def __len__(self) -> int:  #31 (line in Coconut source)
        return self._length  #31 (line in Coconut source)


    def __bool__(self) -> bool:  #33 (line in Coconut source)
        return self._length > 0  #33 (line in Coconut source)


    @_coconut_tco  #35 (line in Coconut source)
    def __toLogStr__(self) -> str:  #35 (line in Coconut source)
        return _coconut_tail_call_of(self.build().decode)(errors="replace")  #35 (line in Coconut source)


    @_coconut_tco  #37 (line in Coconut source)
    def __show__(self) -> str:  #37 (line in Coconut source)
        return _coconut_tail_call_of(show)(self.__toLogStr__())  #37 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #37 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #37 (line in Coconut source)

if TYPE_CHECKING:  #40 (line in Coconut source)
    @_coconut_tco  #40 (line in Coconut source)
    def toLogStr(msg: T.Any) -> LogStr:  #40 (line in Coconut source)
        """
    toLogStr :: ToLogStr msg => msg -> LogStr
    -- of a str (in UTF-8), bytes, a number, a Data.ByteString.Builder, or
    --  anything with monad-logger's __toLogStr__ method, which returns a str
    """  #40 (line in Coconut source)

        _coconut_case_msg_0 = msg  #47 (line in Coconut source)
        if (isinstance)(_coconut_case_msg_0, LogStr):  #47 (line in Coconut source)
            return _coconut_case_msg_0  #47 (line in Coconut source)
        _coconut_case_msg_1 = msg  #48 (line in Coconut source)
        if (isinstance)(_coconut_case_msg_1, str):  #48 (line in Coconut source)
            return LogStr(_coconut_case_msg_1.encode())  #48 (line in Coconut source)
        _coconut_case_msg_2 = msg  #49 (line in Coconut source)
        if (isinstance)(_coconut_case_msg_2, (bytes, bytearray)):  #49 (line in Coconut source)
            return LogStr(bytes(_coconut_case_msg_2))  #49 (line in Coconut source)
        _coconut_case_msg_3 = msg  #50 (line in Coconut source)
        if (isinstance)(_coconut_case_msg_3, Builder):  #50 (line in Coconut source)
            return LogStr(_coconut_case_msg_3.build())  #50 (line in Coconut source)
        _coconut_case_msg_4 = msg  #51 (line in Coconut source)
        if (defines)(_coconut_case_msg_4, "__toLogStr__"):  #51 (line in Coconut source)
            return toLogStr(method(_coconut_case_msg_4, "__toLogStr__")())  #51 (line in Coconut source)
        _coconut_case_msg_5 = _coconut_sentinel  #52 (line in Coconut source)
        if (isinstance)(_coconut_case_msg_5, (int, float)) and not (isinstance)(_coconut_case_msg_5, bool):  #53 (line in Coconut source)
            return toLogStr(show(_coconut_case_msg_5))  #54 (line in Coconut source)
        _coconut_case_msg_6 = _coconut_sentinel  #55 (line in Coconut source)
        return noInstance("ToLogStr", _coconut_case_msg_6)  #55 (line in Coconut source)


else:  #40 (line in Coconut source)
    @_coconut_tco  #40 (line in Coconut source)
    @_coconut_match_params('0 msg', {"msg": 'T.Any', "return": 'LogStr'})  #40 (line in Coconut source)
    def toLogStr(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #40 (line in Coconut source)
        """
    toLogStr :: ToLogStr msg => msg -> LogStr
    -- of a str (in UTF-8), bytes, a number, a Data.ByteString.Builder, or
    --  anything with monad-logger's __toLogStr__ method, which returns a str
    """  #40 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #40 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #40 (line in Coconut source)
        while True:  #40 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #40 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #40 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #40 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #40 (line in Coconut source)
            if not _coconut_match_check_0:  #47 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #47 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("msg" in _coconut_match_kwargs)):  #47 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("msg")  #47 (line in Coconut source)
                    _coconut_match_set_name_msg = _coconut_match_temp_0  #47 (line in Coconut source)
                    if not _coconut_match_kwargs:  #47 (line in Coconut source)
                        _coconut_match_check_0 = True  #47 (line in Coconut source)
                if _coconut_match_check_0:  #47 (line in Coconut source)
                    msg = _coconut_match_set_name_msg  #47 (line in Coconut source)
                    if (isinstance)(msg, LogStr):  #47 (line in Coconut source)

                        return msg  #47 (line in Coconut source)
                    else:  #47 (line in Coconut source)
                        _coconut_match_check_0 = False  #47 (line in Coconut source)

            if not _coconut_match_check_0:  #48 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #48 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("msg" in _coconut_match_kwargs)):  #48 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("msg")  #48 (line in Coconut source)
                    _coconut_match_set_name_msg = _coconut_match_temp_1  #48 (line in Coconut source)
                    if not _coconut_match_kwargs:  #48 (line in Coconut source)
                        _coconut_match_check_0 = True  #48 (line in Coconut source)
                if _coconut_match_check_0:  #48 (line in Coconut source)
                    msg = _coconut_match_set_name_msg  #48 (line in Coconut source)
                    if (isinstance)(msg, str):  #48 (line in Coconut source)

                        return LogStr(msg.encode())  #48 (line in Coconut source)
                    else:  #48 (line in Coconut source)
                        _coconut_match_check_0 = False  #48 (line in Coconut source)

            if not _coconut_match_check_0:  #49 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #49 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("msg" in _coconut_match_kwargs)):  #49 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("msg")  #49 (line in Coconut source)
                    _coconut_match_set_name_msg = _coconut_match_temp_2  #49 (line in Coconut source)
                    if not _coconut_match_kwargs:  #49 (line in Coconut source)
                        _coconut_match_check_0 = True  #49 (line in Coconut source)
                if _coconut_match_check_0:  #49 (line in Coconut source)
                    msg = _coconut_match_set_name_msg  #49 (line in Coconut source)
                    if (isinstance)(msg, (bytes, bytearray)):  #49 (line in Coconut source)

                        return LogStr(bytes(msg))  #49 (line in Coconut source)
                    else:  #49 (line in Coconut source)
                        _coconut_match_check_0 = False  #49 (line in Coconut source)

            if not _coconut_match_check_0:  #50 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #50 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("msg" in _coconut_match_kwargs)):  #50 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("msg")  #50 (line in Coconut source)
                    _coconut_match_set_name_msg = _coconut_match_temp_3  #50 (line in Coconut source)
                    if not _coconut_match_kwargs:  #50 (line in Coconut source)
                        _coconut_match_check_0 = True  #50 (line in Coconut source)
                if _coconut_match_check_0:  #50 (line in Coconut source)
                    msg = _coconut_match_set_name_msg  #50 (line in Coconut source)
                    if (isinstance)(msg, Builder):  #50 (line in Coconut source)

                        return LogStr(msg.build())  #50 (line in Coconut source)
                    else:  #50 (line in Coconut source)
                        _coconut_match_check_0 = False  #50 (line in Coconut source)

            if not _coconut_match_check_0:  #51 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #51 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("msg" in _coconut_match_kwargs)):  #51 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("msg")  #51 (line in Coconut source)
                    _coconut_match_set_name_msg = _coconut_match_temp_4  #51 (line in Coconut source)
                    if not _coconut_match_kwargs:  #51 (line in Coconut source)
                        _coconut_match_check_0 = True  #51 (line in Coconut source)
                if _coconut_match_check_0:  #51 (line in Coconut source)
                    msg = _coconut_match_set_name_msg  #51 (line in Coconut source)
                    if (defines)(msg, "__toLogStr__"):  #51 (line in Coconut source)

                        try:  #51 (line in Coconut source)
                            _coconut_tre_check_0 = toLogStr is _coconut_recursive_func_0  #51 (line in Coconut source)
                        except _coconut.NameError:  #51 (line in Coconut source)
                            _coconut_tre_check_0 = False  #51 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #51 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(method(msg, "__toLogStr__")())  #51 (line in Coconut source)
                            continue  #51 (line in Coconut source)
                        else:  #51 (line in Coconut source)
                            return _coconut_tail_call_of(toLogStr)(method(msg, "__toLogStr__")())  #51 (line in Coconut source)

                    else:  #51 (line in Coconut source)
                        _coconut_match_check_0 = False  #51 (line in Coconut source)

            if not _coconut_match_check_0:  #52 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #52 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("msg" in _coconut_match_kwargs)):  #52 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("msg")  #52 (line in Coconut source)
                    _coconut_match_set_name_msg = _coconut_match_temp_5  #52 (line in Coconut source)
                    if not _coconut_match_kwargs:  #52 (line in Coconut source)
                        _coconut_match_check_0 = True  #52 (line in Coconut source)
                if _coconut_match_check_0:  #52 (line in Coconut source)
                    msg = _coconut_match_set_name_msg  #52 (line in Coconut source)
                    if (isinstance)(msg, (int, float)) and not (isinstance)(msg, bool):  #53 (line in Coconut source)

                        try:  #54 (line in Coconut source)
                            _coconut_tre_check_0 = toLogStr is _coconut_recursive_func_0  #54 (line in Coconut source)
                        except _coconut.NameError:  #54 (line in Coconut source)
                            _coconut_tre_check_0 = False  #54 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #54 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(show(msg))  #52 (line in Coconut source)
                            continue  #52 (line in Coconut source)
                        else:  #54 (line in Coconut source)
                            return _coconut_tail_call_of(toLogStr)(show(msg))  #54 (line in Coconut source)

                    else:  #53 (line in Coconut source)
                        _coconut_match_check_0 = False  #52 (line in Coconut source)

            if not _coconut_match_check_0:  #55 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #55 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("msg" in _coconut_match_kwargs)):  #55 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("msg")  #55 (line in Coconut source)
                    _coconut_match_set_name_msg = _coconut_match_temp_6  #55 (line in Coconut source)
                    if not _coconut_match_kwargs:  #55 (line in Coconut source)
                        _coconut_match_check_0 = True  #55 (line in Coconut source)
                if _coconut_match_check_0:  #55 (line in Coconut source)
                    msg = _coconut_match_set_name_msg  #55 (line in Coconut source)

                    return _coconut_tail_call_of(noInstance)("ToLogStr", msg)  #55 (line in Coconut source)



            if _coconut_match_check_0 is False:  #40 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def toLogStr', _coconut_match_args, _coconut_match_kwargs)  #40 (line in Coconut source)
            return None  #40 (line in Coconut source)

    _coconut_recursive_func_0 = toLogStr  #40 (line in Coconut source)



def logStrLength(msg: LogStr) -> int:  #58 (line in Coconut source)
    """
    logStrLength :: LogStr -> Int
    -- in bytes
    """  #62 (line in Coconut source)
    return msg._length  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(logStrLength)  #58 (line in Coconut source)


@_coconut_tco  #66 (line in Coconut source)
def fromLogStr(msg: LogStr) -> bytes:  #66 (line in Coconut source)
    """
    fromLogStr :: LogStr -> ByteString
    """  #69 (line in Coconut source)
    return _coconut_tail_call_of(msg.build)()  #70 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromLogStr)  #66 (line in Coconut source)


__all__ = [  #73 (line in Coconut source)
    "LogStr",  #74 (line in Coconut source)
    "toLogStr",  #75 (line in Coconut source)
    "logStrLength",  #76 (line in Coconut source)
    "fromLogStr"]  #77 (line in Coconut source)
