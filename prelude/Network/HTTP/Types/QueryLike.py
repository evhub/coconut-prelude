#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xbaf81b29

# Compiled with Coconut version 3.4.0-post_dev34
# This file was compiled from ../../../../prelude-source/Network/HTTP/Types/QueryLike.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.HTTP.Types.QueryLike (from the http-types package): what can be made
into a Query.

    toQuery([("name", "Ann"), ("page", Just("2")), ("draft", nothing)])
        == [(b"name", Just(b"Ann")), (b"page", Just(b"2")), (b"draft", nothing)]

It takes a list of pairs, or of Maybe pairs for those that aren't always
there, or a mapping. A type can say how to make one with a __toQuery__,
__toQueryKey__, or __toQueryValue__ method.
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



import collections.abc as _abc  #13 (line in Coconut source)
if TYPE_CHECKING:  #14 (line in Coconut source)
    import typing as T  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    try:  #14 (line in Coconut source)
        T = _coconut.typing  #14 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #14 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #14 (line in Coconut source)

from prelude.base.instances import defines  #16 (line in Coconut source)
from prelude.base.instances import method  #16 (line in Coconut source)
from prelude.base.instances import noInstance  #16 (line in Coconut source)
from prelude.base.types import Just  #17 (line in Coconut source)
from prelude.base.types import Maybe  #17 (line in Coconut source)
from prelude.base.types import Nothing  #17 (line in Coconut source)
from prelude.Network.HTTP.Types.URI import Query  #18 (line in Coconut source)
from prelude.Network.HTTP.Types.URI import QueryItem  #18 (line in Coconut source)


if TYPE_CHECKING:  #21 (line in Coconut source)
    @_coconut_tco  #21 (line in Coconut source)
    def toQueryKey(key: T.Any) -> bytes:  #21 (line in Coconut source)
        """
    toQueryKey :: QueryKeyLike a => a -> ByteString
    """  #21 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #21 (line in Coconut source)
else:  #21 (line in Coconut source)
    @_coconut_tco  #21 (line in Coconut source)
    @_coconut_match_params('0 key', {"key": 'T.Any', "return": 'bytes'})  #24 (line in Coconut source)
    def toQueryKey(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #21 (line in Coconut source)
        """
    toQueryKey :: QueryKeyLike a => a -> ByteString
    """  #21 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #21 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #21 (line in Coconut source)

        if TYPE_CHECKING:  #21 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #21 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #21 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #21 (line in Coconut source)
        if not _coconut_match_check_0:  #26 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #26 (line in Coconut source)
            if TYPE_CHECKING:  #26 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_sentinel  #26 (line in Coconut source)
                key = _coconut_sentinel  #26 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("key" in _coconut_match_kwargs)):  #26 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("key")  #26 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_0  #26 (line in Coconut source)
                if not _coconut_match_kwargs:  #26 (line in Coconut source)
                    _coconut_match_check_0 = True  #26 (line in Coconut source)
            if _coconut_match_check_0:  #26 (line in Coconut source)
                key = _coconut_match_set_name_key  #26 (line in Coconut source)
                if (defines)(key, "__toQueryKey__"):  #26 (line in Coconut source)

                    return _coconut_tail_call_of(method(key, "__toQueryKey__"))()  #26 (line in Coconut source)
                else:  #26 (line in Coconut source)
                    _coconut_match_check_0 = False  #26 (line in Coconut source)

        if not _coconut_match_check_0:  #27 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #27 (line in Coconut source)
            if TYPE_CHECKING:  #27 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #27 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_sentinel  #27 (line in Coconut source)
                key = _coconut_sentinel  #27 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("key" in _coconut_match_kwargs)):  #27 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("key")  #27 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_1, bytes):  #27 (line in Coconut source)
                    _coconut_match_set_name_key = _coconut_match_temp_1  #27 (line in Coconut source)
                    if not _coconut_match_kwargs:  #27 (line in Coconut source)
                        _coconut_match_check_0 = True  #27 (line in Coconut source)
            if _coconut_match_check_0:  #27 (line in Coconut source)
                key = _coconut_match_set_name_key  #27 (line in Coconut source)

                return key  #27 (line in Coconut source)

        if not _coconut_match_check_0:  #28 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #28 (line in Coconut source)
            if TYPE_CHECKING:  #28 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #28 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_sentinel  #28 (line in Coconut source)
                key = _coconut_sentinel  #28 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("key" in _coconut_match_kwargs)):  #28 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("key")  #28 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_2, str):  #28 (line in Coconut source)
                    _coconut_match_set_name_key = _coconut_match_temp_2  #28 (line in Coconut source)
                    if not _coconut_match_kwargs:  #28 (line in Coconut source)
                        _coconut_match_check_0 = True  #28 (line in Coconut source)
            if _coconut_match_check_0:  #28 (line in Coconut source)
                key = _coconut_match_set_name_key  #28 (line in Coconut source)

                return _coconut_tail_call_of(key.encode)()  #28 (line in Coconut source)

        if not _coconut_match_check_0:  #29 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #29 (line in Coconut source)
            if TYPE_CHECKING:  #29 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #29 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_sentinel  #29 (line in Coconut source)
                key = _coconut_sentinel  #29 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("key" in _coconut_match_kwargs)):  #29 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("key")  #29 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_3  #29 (line in Coconut source)
                if not _coconut_match_kwargs:  #29 (line in Coconut source)
                    _coconut_match_check_0 = True  #29 (line in Coconut source)
            if _coconut_match_check_0:  #29 (line in Coconut source)
                key = _coconut_match_set_name_key  #29 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("QueryKeyLike", key)  #29 (line in Coconut source)



        if _coconut_match_check_0 is False:  #21 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def toQueryKey:', _coconut_match_args, _coconut_match_kwargs)  #21 (line in Coconut source)




if TYPE_CHECKING:  #32 (line in Coconut source)
    @_coconut_tco  #32 (line in Coconut source)
    def toQueryValue(value: T.Any) -> Maybe[bytes]:  #32 (line in Coconut source)
        """
    toQueryValue :: QueryValueLike a => a -> Maybe ByteString
    """  #32 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #32 (line in Coconut source)
else:  #32 (line in Coconut source)
    @_coconut_tco  #32 (line in Coconut source)
    @_coconut_match_params('0 value', {"value": 'T.Any', "return": 'Maybe[bytes]'})  #35 (line in Coconut source)
    def toQueryValue(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #32 (line in Coconut source)
        """
    toQueryValue :: QueryValueLike a => a -> Maybe ByteString
    """  #32 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #32 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #32 (line in Coconut source)
        while True:  #32 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #32 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #32 (line in Coconut source)

            if TYPE_CHECKING:  #32 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #32 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #32 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #32 (line in Coconut source)
            if not _coconut_match_check_1:  #37 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #37 (line in Coconut source)
                if TYPE_CHECKING:  #37 (line in Coconut source)
                    _coconut_match_set_name_value = _coconut_sentinel  #37 (line in Coconut source)
                    value = _coconut_sentinel  #37 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("value" in _coconut_match_kwargs)):  #37 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("value")  #37 (line in Coconut source)
                    _coconut_match_set_name_value = _coconut_match_temp_4  #37 (line in Coconut source)
                    if not _coconut_match_kwargs:  #37 (line in Coconut source)
                        _coconut_match_check_1 = True  #37 (line in Coconut source)
                if _coconut_match_check_1:  #37 (line in Coconut source)
                    value = _coconut_match_set_name_value  #37 (line in Coconut source)
                    if (defines)(value, "__toQueryValue__"):  #37 (line in Coconut source)

                        return _coconut_tail_call_of(method(value, "__toQueryValue__"))()  #37 (line in Coconut source)
                    else:  #37 (line in Coconut source)
                        _coconut_match_check_1 = False  #37 (line in Coconut source)

            if not _coconut_match_check_1:  #38 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #38 (line in Coconut source)
                if TYPE_CHECKING:  #38 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #38 (line in Coconut source)
                    _coconut_match_set_name_value = _coconut_sentinel  #38 (line in Coconut source)
                    value = _coconut_sentinel  #38 (line in Coconut source)
                if _coconut_match_args_len == 1:  #38 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[0]  #38 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_5, Just):  #38 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_5, Just, 'Just', 1)  # type: _coconut_matched_fields  #38 (line in Coconut source)
                        if _coconut_match_temp_6 is not None:  #38 (line in Coconut source)
                            _coconut_match_set_name_value = _coconut_match_temp_6[0]  #38 (line in Coconut source)
                            if not _coconut_match_kwargs:  #38 (line in Coconut source)
                                _coconut_match_check_1 = True  #38 (line in Coconut source)
                if _coconut_match_check_1:  #38 (line in Coconut source)
                    value = _coconut_match_set_name_value  #38 (line in Coconut source)

                    try:  #38 (line in Coconut source)
                        _coconut_tre_check_0 = toQueryValue is _coconut_recursive_func_0  #38 (line in Coconut source)
                    except _coconut.NameError:  #38 (line in Coconut source)
                        _coconut_tre_check_0 = False  #38 (line in Coconut source)
                    if _coconut_tre_check_0:  #38 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(value)  #38 (line in Coconut source)
                        continue  #38 (line in Coconut source)
                    else:  #38 (line in Coconut source)
                        return _coconut_tail_call_of(toQueryValue)(value)  #38 (line in Coconut source)


            if not _coconut_match_check_1:  #39 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #39 (line in Coconut source)
                if TYPE_CHECKING:  #39 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #39 (line in Coconut source)
                    _coconut_match_set_name_value = _coconut_sentinel  #39 (line in Coconut source)
                    value = _coconut_sentinel  #39 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("value" in _coconut_match_kwargs)):  #39 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("value")  #39 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_7, Nothing):  #39 (line in Coconut source)
                        _coconut_match_set_name_value = _coconut_match_temp_7  #39 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_7, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #39 (line in Coconut source)
                        if _coconut_match_temp_8 is not None:  #39 (line in Coconut source)
                            if not _coconut_match_kwargs:  #39 (line in Coconut source)
                                _coconut_match_check_1 = True  #39 (line in Coconut source)
                if _coconut_match_check_1:  #39 (line in Coconut source)
                    value = _coconut_match_set_name_value  #39 (line in Coconut source)

                    return value  #39 (line in Coconut source)

            if not _coconut_match_check_1:  #40 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #40 (line in Coconut source)
                if TYPE_CHECKING:  #40 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #40 (line in Coconut source)
                    _coconut_match_set_name_value = _coconut_sentinel  #40 (line in Coconut source)
                    value = _coconut_sentinel  #40 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("value" in _coconut_match_kwargs)):  #40 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("value")  #40 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_9, bytes):  #40 (line in Coconut source)
                        _coconut_match_set_name_value = _coconut_match_temp_9  #40 (line in Coconut source)
                        if not _coconut_match_kwargs:  #40 (line in Coconut source)
                            _coconut_match_check_1 = True  #40 (line in Coconut source)
                if _coconut_match_check_1:  #40 (line in Coconut source)
                    value = _coconut_match_set_name_value  #40 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(value)  #40 (line in Coconut source)

            if not _coconut_match_check_1:  #41 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #41 (line in Coconut source)
                if TYPE_CHECKING:  #41 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #41 (line in Coconut source)
                    _coconut_match_set_name_value = _coconut_sentinel  #41 (line in Coconut source)
                    value = _coconut_sentinel  #41 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("value" in _coconut_match_kwargs)):  #41 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("value")  #41 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_10, str):  #41 (line in Coconut source)
                        _coconut_match_set_name_value = _coconut_match_temp_10  #41 (line in Coconut source)
                        if not _coconut_match_kwargs:  #41 (line in Coconut source)
                            _coconut_match_check_1 = True  #41 (line in Coconut source)
                if _coconut_match_check_1:  #41 (line in Coconut source)
                    value = _coconut_match_set_name_value  #41 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(value.encode())  #41 (line in Coconut source)

            if not _coconut_match_check_1:  #42 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #42 (line in Coconut source)
                if TYPE_CHECKING:  #42 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #42 (line in Coconut source)
                    _coconut_match_set_name_value = _coconut_sentinel  #42 (line in Coconut source)
                    value = _coconut_sentinel  #42 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("value" in _coconut_match_kwargs)):  #42 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("value")  #42 (line in Coconut source)
                    _coconut_match_set_name_value = _coconut_match_temp_11  #42 (line in Coconut source)
                    if not _coconut_match_kwargs:  #42 (line in Coconut source)
                        _coconut_match_check_1 = True  #42 (line in Coconut source)
                if _coconut_match_check_1:  #42 (line in Coconut source)
                    value = _coconut_match_set_name_value  #42 (line in Coconut source)

                    return _coconut_tail_call_of(noInstance)("QueryValueLike", value)  #42 (line in Coconut source)



            if _coconut_match_check_1 is False:  #32 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def toQueryValue:', _coconut_match_args, _coconut_match_kwargs)  #32 (line in Coconut source)
            return None  #32 (line in Coconut source)

    _coconut_recursive_func_0 = toQueryValue  #32 (line in Coconut source)



if TYPE_CHECKING:  #45 (line in Coconut source)
    @_coconut_tco  #45 (line in Coconut source)
    def _items(item: T.Any) -> _coconut.typing.Sequence[QueryItem]:  #45 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #45 (line in Coconut source)
else:  #45 (line in Coconut source)
    @_coconut_tco  #45 (line in Coconut source)
    @_coconut_match_params('1 item', {"item": 'T.Any', "return": '_coconut.typing.Sequence[QueryItem]'})  #46 (line in Coconut source)
    def _items(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #45 (line in Coconut source)

        def _coconut_mock_1(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #45 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #45 (line in Coconut source)
        while True:  #45 (line in Coconut source)
            _coconut_match_check_2 = False  # type: _coconut.bool  #45 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #45 (line in Coconut source)

            if TYPE_CHECKING:  #45 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #45 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #45 (line in Coconut source)
            if not _coconut_match_check_2:  #47 (line in Coconut source)
                if TYPE_CHECKING:  #47 (line in Coconut source)
                    _coconut_match_set_name_item = _coconut_sentinel  #47 (line in Coconut source)
                    item = _coconut_sentinel  #47 (line in Coconut source)
                if _coconut_match_args_len == 1:  #47 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[0]  #47 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_12, Just):  #47 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, Just, 'Just', 1)  # type: _coconut_matched_fields  #47 (line in Coconut source)
                        if _coconut_match_temp_13 is not None:  #47 (line in Coconut source)
                            _coconut_match_set_name_item = _coconut_match_temp_13[0]  #47 (line in Coconut source)
                            if not _coconut_match_kwargs:  #47 (line in Coconut source)
                                _coconut_match_check_2 = True  #47 (line in Coconut source)
                if _coconut_match_check_2:  #47 (line in Coconut source)
                    item = _coconut_match_set_name_item  #47 (line in Coconut source)

                    try:  #47 (line in Coconut source)
                        _coconut_tre_check_0 = _items is _coconut_recursive_func_1  #47 (line in Coconut source)
                    except _coconut.NameError:  #47 (line in Coconut source)
                        _coconut_tre_check_0 = False  #47 (line in Coconut source)
                    if _coconut_tre_check_0:  #47 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_1(item)  #47 (line in Coconut source)
                        continue  #47 (line in Coconut source)
                    else:  #47 (line in Coconut source)
                        return _coconut_tail_call_of(_items)(item)  #47 (line in Coconut source)


            if not _coconut_match_check_2:  #48 (line in Coconut source)
                if TYPE_CHECKING:  #48 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #48 (line in Coconut source)
                if _coconut_match_args_len == 1:  #48 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[0]  #48 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_14, Nothing):  #48 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_14, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #48 (line in Coconut source)
                        if _coconut_match_temp_15 is not None:  #48 (line in Coconut source)
                            if not _coconut_match_kwargs:  #48 (line in Coconut source)
                                _coconut_match_check_2 = True  #48 (line in Coconut source)
                if _coconut_match_check_2:  #48 (line in Coconut source)

                    return []  #48 (line in Coconut source)

            if not _coconut_match_check_2:  #49 (line in Coconut source)
                if TYPE_CHECKING:  #49 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #49 (line in Coconut source)
                    _coconut_match_set_name_key = _coconut_sentinel  #49 (line in Coconut source)
                    _coconut_match_set_name_value = _coconut_sentinel  #49 (line in Coconut source)
                    key = _coconut_sentinel  #49 (line in Coconut source)
                    value = _coconut_sentinel  #49 (line in Coconut source)
                if _coconut_match_args_len == 1:  #49 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[0]  #49 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list) or _coconut.isinstance(_coconut_match_temp_16, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_16) == 2):  #49 (line in Coconut source)
                        _coconut_match_set_name_key = _coconut_match_temp_16[0]  #49 (line in Coconut source)
                        _coconut_match_set_name_value = _coconut_match_temp_16[1]  #49 (line in Coconut source)
                        if not _coconut_match_kwargs:  #49 (line in Coconut source)
                            _coconut_match_check_2 = True  #49 (line in Coconut source)
                if _coconut_match_check_2:  #49 (line in Coconut source)
                    key = _coconut_match_set_name_key  #49 (line in Coconut source)
                    value = _coconut_match_set_name_value  #49 (line in Coconut source)
                    if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_16, _coconut.str_like_types)):  #49 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _items:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #49 (line in Coconut source)

                    return [(toQueryKey(key), toQueryValue(value)),]  #49 (line in Coconut source)



            if _coconut_match_check_2 is False:  #45 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _items:', _coconut_match_args, _coconut_match_kwargs)  #45 (line in Coconut source)
            return None  #45 (line in Coconut source)

    _coconut_recursive_func_1 = _items  #45 (line in Coconut source)



if TYPE_CHECKING:  #52 (line in Coconut source)
    @_coconut_tco  #52 (line in Coconut source)
    def toQuery(query: T.Any) -> Query:  #52 (line in Coconut source)
        """
    toQuery :: QueryLike a => a -> Query
    """  #52 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #52 (line in Coconut source)
else:  #52 (line in Coconut source)
    @_coconut_tco  #52 (line in Coconut source)
    @_coconut_match_params('0 query', {"query": 'T.Any', "return": 'Query'})  #55 (line in Coconut source)
    def toQuery(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #52 (line in Coconut source)
        """
    toQuery :: QueryLike a => a -> Query
    """  #52 (line in Coconut source)
        def _coconut_mock_2(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #52 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #52 (line in Coconut source)
        while True:  #52 (line in Coconut source)

            _coconut_match_check_3 = False  # type: _coconut.bool  #52 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #52 (line in Coconut source)

            if TYPE_CHECKING:  #52 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #52 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #52 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #52 (line in Coconut source)
            if not _coconut_match_check_3:  #57 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #57 (line in Coconut source)
                if TYPE_CHECKING:  #57 (line in Coconut source)
                    _coconut_match_set_name_query = _coconut_sentinel  #57 (line in Coconut source)
                    query = _coconut_sentinel  #57 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("query" in _coconut_match_kwargs)):  #57 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("query")  #57 (line in Coconut source)
                    _coconut_match_set_name_query = _coconut_match_temp_17  #57 (line in Coconut source)
                    if not _coconut_match_kwargs:  #57 (line in Coconut source)
                        _coconut_match_check_3 = True  #57 (line in Coconut source)
                if _coconut_match_check_3:  #57 (line in Coconut source)
                    query = _coconut_match_set_name_query  #57 (line in Coconut source)
                    if (defines)(query, "__toQuery__"):  #57 (line in Coconut source)

                        return _coconut_tail_call_of(method(query, "__toQuery__"))()  #57 (line in Coconut source)
                    else:  #57 (line in Coconut source)
                        _coconut_match_check_3 = False  #57 (line in Coconut source)

            if not _coconut_match_check_3:  #58 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #58 (line in Coconut source)
                if TYPE_CHECKING:  #58 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #58 (line in Coconut source)
                    _coconut_match_set_name_query = _coconut_sentinel  #58 (line in Coconut source)
                    query = _coconut_sentinel  #58 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("query" in _coconut_match_kwargs)):  #58 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("query")  #58 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_18, _abc.Mapping):  #58 (line in Coconut source)
                        _coconut_match_set_name_query = _coconut_match_temp_18  #58 (line in Coconut source)
                        if not _coconut_match_kwargs:  #58 (line in Coconut source)
                            _coconut_match_check_3 = True  #58 (line in Coconut source)
                if _coconut_match_check_3:  #58 (line in Coconut source)
                    query = _coconut_match_set_name_query  #58 (line in Coconut source)

                    try:  #58 (line in Coconut source)
                        _coconut_tre_check_0 = toQuery is _coconut_recursive_func_2  #58 (line in Coconut source)
                    except _coconut.NameError:  #58 (line in Coconut source)
                        _coconut_tre_check_0 = False  #58 (line in Coconut source)
                    if _coconut_tre_check_0:  #58 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_2(list(query.items()))  #58 (line in Coconut source)
                        continue  #58 (line in Coconut source)
                    else:  #58 (line in Coconut source)
                        return _coconut_tail_call_of(toQuery)(list(query.items()))  #58 (line in Coconut source)


            if not _coconut_match_check_3:  #59 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #59 (line in Coconut source)
                if TYPE_CHECKING:  #59 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #59 (line in Coconut source)
                    _coconut_match_set_name_query = _coconut_sentinel  #59 (line in Coconut source)
                    query = _coconut_sentinel  #59 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("query" in _coconut_match_kwargs)):  #59 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("query")  #59 (line in Coconut source)
                    _coconut_match_set_name_query = _coconut_match_temp_19  #59 (line in Coconut source)
                    if not _coconut_match_kwargs:  #59 (line in Coconut source)
                        _coconut_match_check_3 = True  #59 (line in Coconut source)
                if _coconut_match_check_3:  #59 (line in Coconut source)
                    query = _coconut_match_set_name_query  #59 (line in Coconut source)

                    return ((list)(  #63 (line in Coconut source)
                        (flatten)(  #62 (line in Coconut source)
                        (map)(_items, query))))  #61 (line in Coconut source)



            if _coconut_match_check_3 is False:  #52 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def toQuery:', _coconut_match_args, _coconut_match_kwargs)  #52 (line in Coconut source)
            return None  #52 (line in Coconut source)

    _coconut_recursive_func_2 = toQuery  #52 (line in Coconut source)



__all__ = [  #67 (line in Coconut source)
    "toQueryKey",  #68 (line in Coconut source)
    "toQueryValue",  #69 (line in Coconut source)
    "toQuery"]  #70 (line in Coconut source)
