#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x60478a72

# Compiled with Coconut version 3.4.0-post_dev34
# This file was compiled from ../../../../prelude-source/Network/HTTP/Media/Accept.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.HTTP.Media.Accept: what can be asked for in an Accept header, or one
like it, and compared with what there is.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev34', '39', True)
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #6 (line in Coconut source)

from prelude.base.instances import defines  #8 (line in Coconut source)
from prelude.base.instances import method  #8 (line in Coconut source)
from prelude.base.instances import noInstance  #8 (line in Coconut source)
from prelude.base.types import Just  #9 (line in Coconut source)
from prelude.base.types import Maybe  #9 (line in Coconut source)
from prelude.Data.CaseInsensitive import mk  #10 (line in Coconut source)


class Accept(T.Protocol):  #13 (line in Coconut source)
    """
    class Show a => Accept a where
        parseAccept :: ByteString -> Maybe a
        matches, moreSpecificThan :: a -> a -> Bool
        hasExtensionParameters :: Proxy a -> Bool
    -- defined with __parseAccept__ (a static method), __matches__, and
    --  __moreSpecificThan__, and __hasExtensionParameters__ (also static) if
    --  there can be parameters after a quality
    """  #22 (line in Coconut source)

    @staticmethod  #24 (line in Coconut source)
    def __parseAccept__(s: bytes) -> Maybe[T.Any]:  #25 (line in Coconut source)
        ...  #25 (line in Coconut source)


    def __matches__(self, other: T.Any, /) -> bool:  #27 (line in Coconut source)
        ...  #27 (line in Coconut source)


    def __moreSpecificThan__(self, other: T.Any, /) -> bool:  #29 (line in Coconut source)
        ...  #29 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #29 (line in Coconut source)

if TYPE_CHECKING:  #32 (line in Coconut source)
    _coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #32 (line in Coconut source)
    @_coconut_tco  #32 (line in Coconut source)
    def parseAccept(tp: T.Type[_coconut_typevar_A_0], s: bytes) -> Maybe[_coconut_typevar_A_0]:  #32 (line in Coconut source)
        """
    parseAccept :: Accept a => ByteString -> Maybe a
    -- parseAccept(MediaType, b"text/html"); any bytes are one themselves
    """  #32 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #32 (line in Coconut source)
else:  #32 (line in Coconut source)
    @_coconut_tco  #32 (line in Coconut source)
    @_coconut_match_params('0 tp, s', {"s": 'bytes'})  #36 (line in Coconut source)
    def parseAccept(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #32 (line in Coconut source)
        """
    parseAccept :: Accept a => ByteString -> Maybe a
    -- parseAccept(MediaType, b"text/html"); any bytes are one themselves
    """  #32 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #32 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #32 (line in Coconut source)

        if TYPE_CHECKING:  #32 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #32 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #32 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #32 (line in Coconut source)
        if not _coconut_match_check_0:  #38 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #38 (line in Coconut source)
            if TYPE_CHECKING:  #38 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #38 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #38 (line in Coconut source)
                tp = _coconut_sentinel  #38 (line in Coconut source)
                s = _coconut_sentinel  #38 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)):  #38 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #38 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #38 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_0  #38 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_1  #38 (line in Coconut source)
                if not _coconut_match_kwargs:  #38 (line in Coconut source)
                    _coconut_match_check_0 = True  #38 (line in Coconut source)
            if _coconut_match_check_0:  #38 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #38 (line in Coconut source)
                s = _coconut_match_set_name_s  #38 (line in Coconut source)
                if (defines)(tp, "__parseAccept__"):  #38 (line in Coconut source)

                    return _coconut_tail_call_of(method(tp, "__parseAccept__"))(s)  #38 (line in Coconut source)
                else:  #38 (line in Coconut source)
                    _coconut_match_check_0 = False  #38 (line in Coconut source)

        if not _coconut_match_check_0:  #39 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #39 (line in Coconut source)
            if TYPE_CHECKING:  #39 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #39 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #39 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #39 (line in Coconut source)
                tp = _coconut_sentinel  #39 (line in Coconut source)
                s = _coconut_sentinel  #39 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)):  #39 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #39 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #39 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_2  #39 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_3  #39 (line in Coconut source)
                if not _coconut_match_kwargs:  #39 (line in Coconut source)
                    _coconut_match_check_0 = True  #39 (line in Coconut source)
            if _coconut_match_check_0:  #39 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #39 (line in Coconut source)
                s = _coconut_match_set_name_s  #39 (line in Coconut source)
                if tp is bytes:  #39 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(s)  #39 (line in Coconut source)
                else:  #39 (line in Coconut source)
                    _coconut_match_check_0 = False  #39 (line in Coconut source)

        if not _coconut_match_check_0:  #40 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #40 (line in Coconut source)
            if TYPE_CHECKING:  #40 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #40 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #40 (line in Coconut source)
                tp = _coconut_sentinel  #40 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("tp" not in _coconut_match_kwargs):  #40 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[0]  #40 (line in Coconut source)
                if not _coconut_match_kwargs:  #40 (line in Coconut source)
                    _coconut_match_check_0 = True  #40 (line in Coconut source)
            if _coconut_match_check_0:  #40 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #40 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Accept", tp)  #40 (line in Coconut source)



        if _coconut_match_check_0 is False:  #32 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def parseAccept[A]:', _coconut_match_args, _coconut_match_kwargs)  #32 (line in Coconut source)




if TYPE_CHECKING:  #43 (line in Coconut source)
    @_coconut_tco  #43 (line in Coconut source)
    def matches(x: T.Any, pattern: T.Any) -> bool:  #43 (line in Coconut source)
        """
    matches :: Accept a => a -> a -> Bool
    -- whether the first is one of those that the second stands for:
    --  text/html matches text/*
    """  #43 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #43 (line in Coconut source)
else:  #43 (line in Coconut source)
    @_coconut_tco  #43 (line in Coconut source)
    @_coconut_match_params('0 x, pattern', {"x": 'T.Any', "pattern": 'T.Any', "return": 'bool'})  #48 (line in Coconut source)
    def matches(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #43 (line in Coconut source)
        """
    matches :: Accept a => a -> a -> Bool
    -- whether the first is one of those that the second stands for:
    --  text/html matches text/*
    """  #43 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #43 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #43 (line in Coconut source)

        if TYPE_CHECKING:  #43 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #43 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #43 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #43 (line in Coconut source)
        if not _coconut_match_check_1:  #50 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #50 (line in Coconut source)
            if TYPE_CHECKING:  #50 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #50 (line in Coconut source)
                _coconut_match_set_name_pattern = _coconut_sentinel  #50 (line in Coconut source)
                x = _coconut_sentinel  #50 (line in Coconut source)
                pattern = _coconut_sentinel  #50 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("pattern" in _coconut_match_kwargs)):  #50 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #50 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("pattern")  #50 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_4  #50 (line in Coconut source)
                _coconut_match_set_name_pattern = _coconut_match_temp_5  #50 (line in Coconut source)
                if not _coconut_match_kwargs:  #50 (line in Coconut source)
                    _coconut_match_check_1 = True  #50 (line in Coconut source)
            if _coconut_match_check_1:  #50 (line in Coconut source)
                x = _coconut_match_set_name_x  #50 (line in Coconut source)
                pattern = _coconut_match_set_name_pattern  #50 (line in Coconut source)
                if (defines)(x, "__matches__"):  #50 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__matches__"))(pattern)  #50 (line in Coconut source)
                else:  #50 (line in Coconut source)
                    _coconut_match_check_1 = False  #50 (line in Coconut source)

        if not _coconut_match_check_1:  #51 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #51 (line in Coconut source)
            if TYPE_CHECKING:  #51 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #51 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #51 (line in Coconut source)
                _coconut_match_set_name_pattern = _coconut_sentinel  #51 (line in Coconut source)
                x = _coconut_sentinel  #51 (line in Coconut source)
                pattern = _coconut_sentinel  #51 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("pattern" in _coconut_match_kwargs)):  #51 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #51 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("pattern")  #51 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_6  #51 (line in Coconut source)
                _coconut_match_set_name_pattern = _coconut_match_temp_7  #51 (line in Coconut source)
                if not _coconut_match_kwargs:  #51 (line in Coconut source)
                    _coconut_match_check_1 = True  #51 (line in Coconut source)
            if _coconut_match_check_1:  #51 (line in Coconut source)
                x = _coconut_match_set_name_x  #51 (line in Coconut source)
                pattern = _coconut_match_set_name_pattern  #51 (line in Coconut source)

                return mk(x) == mk(pattern)  #51 (line in Coconut source)



        if _coconut_match_check_1 is False:  #43 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def matches:', _coconut_match_args, _coconut_match_kwargs)  #43 (line in Coconut source)




if TYPE_CHECKING:  #54 (line in Coconut source)
    @_coconut_tco  #54 (line in Coconut source)
    def moreSpecificThan(x: T.Any, other: T.Any) -> bool:  #54 (line in Coconut source)
        """
    moreSpecificThan :: Accept a => a -> a -> Bool
    """  #54 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #54 (line in Coconut source)
else:  #54 (line in Coconut source)
    @_coconut_tco  #54 (line in Coconut source)
    @_coconut_match_params('0 x, other', {"x": 'T.Any', "other": 'T.Any', "return": 'bool'})  #57 (line in Coconut source)
    def moreSpecificThan(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #54 (line in Coconut source)
        """
    moreSpecificThan :: Accept a => a -> a -> Bool
    """  #54 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #54 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #54 (line in Coconut source)

        if TYPE_CHECKING:  #54 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #54 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #54 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #54 (line in Coconut source)
        if not _coconut_match_check_2:  #59 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #59 (line in Coconut source)
            if TYPE_CHECKING:  #59 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #59 (line in Coconut source)
                _coconut_match_set_name_other = _coconut_sentinel  #59 (line in Coconut source)
                x = _coconut_sentinel  #59 (line in Coconut source)
                other = _coconut_sentinel  #59 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("other" in _coconut_match_kwargs)):  #59 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #59 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("other")  #59 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_8  #59 (line in Coconut source)
                _coconut_match_set_name_other = _coconut_match_temp_9  #59 (line in Coconut source)
                if not _coconut_match_kwargs:  #59 (line in Coconut source)
                    _coconut_match_check_2 = True  #59 (line in Coconut source)
            if _coconut_match_check_2:  #59 (line in Coconut source)
                x = _coconut_match_set_name_x  #59 (line in Coconut source)
                other = _coconut_match_set_name_other  #59 (line in Coconut source)
                if (defines)(x, "__moreSpecificThan__"):  #59 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__moreSpecificThan__"))(other)  #59 (line in Coconut source)
                else:  #59 (line in Coconut source)
                    _coconut_match_check_2 = False  #59 (line in Coconut source)

        if not _coconut_match_check_2:  #60 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #60 (line in Coconut source)
            if TYPE_CHECKING:  #60 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #60 (line in Coconut source)
            if _coconut_match_args_len == 2:  #60 (line in Coconut source)
                if not _coconut_match_kwargs:  #60 (line in Coconut source)
                    _coconut_match_check_2 = True  #60 (line in Coconut source)
            if _coconut_match_check_2:  #60 (line in Coconut source)

                return False  #60 (line in Coconut source)



        if _coconut_match_check_2 is False:  #54 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def moreSpecificThan:', _coconut_match_args, _coconut_match_kwargs)  #54 (line in Coconut source)




if TYPE_CHECKING:  #63 (line in Coconut source)
    @_coconut_tco  #63 (line in Coconut source)
    def hasExtensionParameters(tp: T.Any) -> bool:  #63 (line in Coconut source)
        """
    hasExtensionParameters :: Accept a => Proxy a -> Bool
    """  #63 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #63 (line in Coconut source)
else:  #63 (line in Coconut source)
    @_coconut_tco  #63 (line in Coconut source)
    @_coconut_match_params('0 tp', {"tp": 'T.Any', "return": 'bool'})  #66 (line in Coconut source)
    def hasExtensionParameters(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #63 (line in Coconut source)
        """
    hasExtensionParameters :: Accept a => Proxy a -> Bool
    """  #63 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #63 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #63 (line in Coconut source)

        if TYPE_CHECKING:  #63 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #63 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #63 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #63 (line in Coconut source)
        if not _coconut_match_check_3:  #68 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #68 (line in Coconut source)
            if TYPE_CHECKING:  #68 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #68 (line in Coconut source)
                tp = _coconut_sentinel  #68 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)):  #68 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #68 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_10  #68 (line in Coconut source)
                if not _coconut_match_kwargs:  #68 (line in Coconut source)
                    _coconut_match_check_3 = True  #68 (line in Coconut source)
            if _coconut_match_check_3:  #68 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #68 (line in Coconut source)
                if (defines)(tp, "__hasExtensionParameters__"):  #68 (line in Coconut source)

                    return _coconut_tail_call_of(method(tp, "__hasExtensionParameters__"))()  #68 (line in Coconut source)
                else:  #68 (line in Coconut source)
                    _coconut_match_check_3 = False  #68 (line in Coconut source)

        if not _coconut_match_check_3:  #69 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #69 (line in Coconut source)
            if TYPE_CHECKING:  #69 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #69 (line in Coconut source)
            if _coconut_match_args_len == 1:  #69 (line in Coconut source)
                if not _coconut_match_kwargs:  #69 (line in Coconut source)
                    _coconut_match_check_3 = True  #69 (line in Coconut source)
            if _coconut_match_check_3:  #69 (line in Coconut source)

                return False  #69 (line in Coconut source)



        if _coconut_match_check_3 is False:  #63 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def hasExtensionParameters:', _coconut_match_args, _coconut_match_kwargs)  #63 (line in Coconut source)




__all__ = [  #72 (line in Coconut source)
    "Accept",  #73 (line in Coconut source)
    "parseAccept",  #74 (line in Coconut source)
    "matches",  #75 (line in Coconut source)
    "moreSpecificThan",  #76 (line in Coconut source)
    "hasExtensionParameters"]  #77 (line in Coconut source)
