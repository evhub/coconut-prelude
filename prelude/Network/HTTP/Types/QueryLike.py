#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x4d8cd3da

# Compiled with Coconut version 3.4.0-post_dev140
# This file was compiled from ../../../../prelude-source/Network/HTTP/Types/QueryLike.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.HTTP.Types.QueryLike (from the http-types package): what can be made
into a Query.

    toQuery([("name", "Ann"), ("page", Just("2")), ("draft", nothing)]) == [
        (b"name", Just(b"Ann")), (b"page", Just(b"2")), (b"draft", nothing)
    ]

It takes a list of pairs, or of Maybe pairs for those that aren't always
there, or a mapping. A type can say how to make one with a __toQuery__,
__toQueryKey__, or __toQueryValue__ method.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev140', '39', True)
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



import collections.abc as _abc  #14 (line in Coconut source)
if TYPE_CHECKING:  #15 (line in Coconut source)
    import typing as T  #15 (line in Coconut source)
else:  #15 (line in Coconut source)
    try:  #15 (line in Coconut source)
        T = _coconut.typing  #15 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #15 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #15 (line in Coconut source)

from prelude.base.instances import defines  #17 (line in Coconut source)
from prelude.base.instances import method  #17 (line in Coconut source)
from prelude.base.instances import noInstance  #17 (line in Coconut source)
from prelude.base.types import Just  #18 (line in Coconut source)
from prelude.base.types import Maybe  #18 (line in Coconut source)
from prelude.base.types import Nothing  #18 (line in Coconut source)
from prelude.Network.HTTP.Types.URI import Query  #19 (line in Coconut source)
from prelude.Network.HTTP.Types.URI import QueryItem  #19 (line in Coconut source)


if TYPE_CHECKING:  #22 (line in Coconut source)
    @_coconut_tco  #22 (line in Coconut source)
    def toQueryKey(key: T.Any) -> bytes:  #22 (line in Coconut source)
        """
    toQueryKey :: QueryKeyLike a => a -> ByteString
    """  #22 (line in Coconut source)

        _coconut_case_key_0 = key  #27 (line in Coconut source)
        if (defines)(_coconut_case_key_0, "__toQueryKey__"):  #27 (line in Coconut source)
            return method(_coconut_case_key_0, "__toQueryKey__")()  #27 (line in Coconut source)
        if _coconut.isinstance(key, bytes):  #28 (line in Coconut source)
            _coconut_case_key_1 = _coconut_sentinel  #28 (line in Coconut source)
            return _coconut_case_key_1  #28 (line in Coconut source)
        if _coconut.isinstance(key, str):  #29 (line in Coconut source)
            _coconut_case_key_2 = _coconut_sentinel  #29 (line in Coconut source)
            return _coconut_case_key_2.encode()  #29 (line in Coconut source)
        _coconut_case_key_3 = _coconut_sentinel  #30 (line in Coconut source)
        return noInstance("QueryKeyLike", _coconut_case_key_3)  #30 (line in Coconut source)


else:  #22 (line in Coconut source)
    @_coconut_tco  #22 (line in Coconut source)
    @_coconut_match_params('0 key', {"key": 'T.Any', "return": 'bytes'})  #22 (line in Coconut source)
    def toQueryKey(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #22 (line in Coconut source)
        """
    toQueryKey :: QueryKeyLike a => a -> ByteString
    """  #22 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #22 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #22 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #22 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #22 (line in Coconut source)
        if not _coconut_match_check_0:  #27 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #27 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("key" in _coconut_match_kwargs)):  #27 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("key")  #27 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_0  #27 (line in Coconut source)
                if not _coconut_match_kwargs:  #27 (line in Coconut source)
                    _coconut_match_check_0 = True  #27 (line in Coconut source)
            if _coconut_match_check_0:  #27 (line in Coconut source)
                key = _coconut_match_set_name_key  #27 (line in Coconut source)
                if (defines)(key, "__toQueryKey__"):  #27 (line in Coconut source)

                    return _coconut_tail_call_of(method(key, "__toQueryKey__"))()  #27 (line in Coconut source)
                else:  #27 (line in Coconut source)
                    _coconut_match_check_0 = False  #27 (line in Coconut source)

        if not _coconut_match_check_0:  #28 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #28 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("key" in _coconut_match_kwargs)):  #28 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("key")  #28 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_1, bytes):  #28 (line in Coconut source)
                    _coconut_match_set_name_key = _coconut_match_temp_1  #28 (line in Coconut source)
                    if not _coconut_match_kwargs:  #28 (line in Coconut source)
                        _coconut_match_check_0 = True  #28 (line in Coconut source)
            if _coconut_match_check_0:  #28 (line in Coconut source)
                key = _coconut_match_set_name_key  #28 (line in Coconut source)

                return key  #28 (line in Coconut source)

        if not _coconut_match_check_0:  #29 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #29 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("key" in _coconut_match_kwargs)):  #29 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("key")  #29 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_2, str):  #29 (line in Coconut source)
                    _coconut_match_set_name_key = _coconut_match_temp_2  #29 (line in Coconut source)
                    if not _coconut_match_kwargs:  #29 (line in Coconut source)
                        _coconut_match_check_0 = True  #29 (line in Coconut source)
            if _coconut_match_check_0:  #29 (line in Coconut source)
                key = _coconut_match_set_name_key  #29 (line in Coconut source)

                return _coconut_tail_call_of(key.encode)()  #29 (line in Coconut source)

        if not _coconut_match_check_0:  #30 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #30 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("key" in _coconut_match_kwargs)):  #30 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("key")  #30 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_3  #30 (line in Coconut source)
                if not _coconut_match_kwargs:  #30 (line in Coconut source)
                    _coconut_match_check_0 = True  #30 (line in Coconut source)
            if _coconut_match_check_0:  #30 (line in Coconut source)
                key = _coconut_match_set_name_key  #30 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("QueryKeyLike", key)  #30 (line in Coconut source)



        if _coconut_match_check_0 is False:  #22 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def toQueryKey', _coconut_match_args, _coconut_match_kwargs)  #22 (line in Coconut source)




if TYPE_CHECKING:  #33 (line in Coconut source)
    @_coconut_tco  #33 (line in Coconut source)
    def toQueryValue(value: T.Any) -> Maybe[bytes]:  #33 (line in Coconut source)
        """
    toQueryValue :: QueryValueLike a => a -> Maybe ByteString
    """  #33 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #42 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #43 (line in Coconut source)
        _coconut_case_value_0 = value  #38 (line in Coconut source)
        if (defines)(_coconut_case_value_0, "__toQueryValue__"):  #40 (line in Coconut source)
            return method(_coconut_case_value_0, "__toQueryValue__")()  #41 (line in Coconut source)
        if _coconut.isinstance(value, Just):  #42 (line in Coconut source)
            _coconut_case_value_1 = _coconut_sentinel  #42 (line in Coconut source)
            return toQueryValue(_coconut_case_value_1)  #42 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #43 (line in Coconut source)
        if _coconut.is_instance(value, _coconut_case_instance_0):  #43 (line in Coconut source)
            _coconut_case_value_2 = _coconut_sentinel  #43 (line in Coconut source)
            return _coconut_case_value_2  #43 (line in Coconut source)
        if _coconut.isinstance(value, bytes):  #44 (line in Coconut source)
            _coconut_case_value_3 = _coconut_sentinel  #44 (line in Coconut source)
            return Just(_coconut_case_value_3)  #44 (line in Coconut source)
        if _coconut.isinstance(value, str):  #45 (line in Coconut source)
            _coconut_case_value_4 = _coconut_sentinel  #45 (line in Coconut source)
            return Just(_coconut_case_value_4.encode())  #45 (line in Coconut source)
        _coconut_case_value_5 = _coconut_sentinel  #46 (line in Coconut source)
        return noInstance("QueryValueLike", _coconut_case_value_5)  #46 (line in Coconut source)


else:  #33 (line in Coconut source)
    @_coconut_tco  #33 (line in Coconut source)
    @_coconut_match_params('0 value', {"value": 'T.Any', "return": 'Maybe[bytes]'})  #33 (line in Coconut source)
    def toQueryValue(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #33 (line in Coconut source)
        """
    toQueryValue :: QueryValueLike a => a -> Maybe ByteString
    """  #33 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #33 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #33 (line in Coconut source)
        while True:  #33 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #33 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #33 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #33 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #33 (line in Coconut source)
            if not _coconut_match_check_1:  #38 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #38 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("value" in _coconut_match_kwargs)):  #38 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("value")  #38 (line in Coconut source)
                    _coconut_match_set_name_value = _coconut_match_temp_4  #38 (line in Coconut source)
                    if not _coconut_match_kwargs:  #38 (line in Coconut source)
                        _coconut_match_check_1 = True  #38 (line in Coconut source)
                if _coconut_match_check_1:  #38 (line in Coconut source)
                    value = _coconut_match_set_name_value  #38 (line in Coconut source)
                    if (defines)(value, "__toQueryValue__"):  #40 (line in Coconut source)

                        return _coconut_tail_call_of(method(value, "__toQueryValue__"))()  #41 (line in Coconut source)
                    else:  #40 (line in Coconut source)
                        _coconut_match_check_1 = False  #38 (line in Coconut source)

            if not _coconut_match_check_1:  #42 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #42 (line in Coconut source)
                if _coconut_match_args_len == 1:  #42 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[0]  #42 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_5, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #42 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_5, Just, 'Just', 1)  # type: _coconut_matched_fields  #42 (line in Coconut source)
                        if _coconut_match_temp_6 is not None:  #42 (line in Coconut source)
                            _coconut_match_set_name_value = _coconut_match_temp_6[0]  #42 (line in Coconut source)
                            if not _coconut_match_kwargs:  #42 (line in Coconut source)
                                _coconut_match_check_1 = True  #42 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_6 is None:  #42 (line in Coconut source)
                            _coconut_match_check_1 = None  #42 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_5, Just, 'Just', 1, ())  #42 (line in Coconut source)
                if _coconut_match_check_1:  #42 (line in Coconut source)
                    value = _coconut_match_set_name_value  #42 (line in Coconut source)

                    try:  #42 (line in Coconut source)
                        _coconut_tre_check_0 = toQueryValue is _coconut_recursive_func_0  #42 (line in Coconut source)
                    except _coconut.NameError:  #42 (line in Coconut source)
                        _coconut_tre_check_0 = False  #42 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #42 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(value)  #42 (line in Coconut source)
                        continue  #42 (line in Coconut source)
                    else:  #42 (line in Coconut source)
                        return _coconut_tail_call_of(toQueryValue)(value)  #42 (line in Coconut source)


            if not _coconut_match_check_1:  #43 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #43 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("value" in _coconut_match_kwargs)):  #43 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("value")  #43 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_7, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #43 (line in Coconut source)
                        _coconut_match_set_name_value = _coconut_match_temp_7  #43 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_7, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #43 (line in Coconut source)
                        if _coconut_match_temp_8 is not None:  #43 (line in Coconut source)
                            if not _coconut_match_kwargs:  #43 (line in Coconut source)
                                _coconut_match_check_1 = True  #43 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_8 is None:  #43 (line in Coconut source)
                            _coconut_match_check_1 = None  #43 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_7, Nothing, 'Nothing', 0, ())  #43 (line in Coconut source)
                if _coconut_match_check_1:  #43 (line in Coconut source)
                    value = _coconut_match_set_name_value  #43 (line in Coconut source)

                    return value  #43 (line in Coconut source)

            if not _coconut_match_check_1:  #44 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #44 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("value" in _coconut_match_kwargs)):  #44 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("value")  #44 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_9, bytes):  #44 (line in Coconut source)
                        _coconut_match_set_name_value = _coconut_match_temp_9  #44 (line in Coconut source)
                        if not _coconut_match_kwargs:  #44 (line in Coconut source)
                            _coconut_match_check_1 = True  #44 (line in Coconut source)
                if _coconut_match_check_1:  #44 (line in Coconut source)
                    value = _coconut_match_set_name_value  #44 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(value)  #44 (line in Coconut source)

            if not _coconut_match_check_1:  #45 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #45 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("value" in _coconut_match_kwargs)):  #45 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("value")  #45 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_10, str):  #45 (line in Coconut source)
                        _coconut_match_set_name_value = _coconut_match_temp_10  #45 (line in Coconut source)
                        if not _coconut_match_kwargs:  #45 (line in Coconut source)
                            _coconut_match_check_1 = True  #45 (line in Coconut source)
                if _coconut_match_check_1:  #45 (line in Coconut source)
                    value = _coconut_match_set_name_value  #45 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(value.encode())  #45 (line in Coconut source)

            if not _coconut_match_check_1:  #46 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #46 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("value" in _coconut_match_kwargs)):  #46 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("value")  #46 (line in Coconut source)
                    _coconut_match_set_name_value = _coconut_match_temp_11  #46 (line in Coconut source)
                    if not _coconut_match_kwargs:  #46 (line in Coconut source)
                        _coconut_match_check_1 = True  #46 (line in Coconut source)
                if _coconut_match_check_1:  #46 (line in Coconut source)
                    value = _coconut_match_set_name_value  #46 (line in Coconut source)

                    return _coconut_tail_call_of(noInstance)("QueryValueLike", value)  #46 (line in Coconut source)



            if not _coconut_match_check_1:  #33 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def toQueryValue', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_0)  #33 (line in Coconut source)
            return None  #33 (line in Coconut source)

    _coconut_recursive_func_0 = toQueryValue  #33 (line in Coconut source)



if TYPE_CHECKING:  #49 (line in Coconut source)
    @_coconut_tco  #49 (line in Coconut source)
    def _items(item: T.Any) -> _coconut.typing.Sequence[QueryItem]:  #49 (line in Coconut source)

        _coconut_case_fields_2 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #51 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #52 (line in Coconut source)
        if _coconut.isinstance(item, Just):  #51 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(item))[0]  #51 (line in Coconut source)
            return _items(_coconut_case_item_0)  #51 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #52 (line in Coconut source)
        if _coconut.is_instance(item, _coconut_case_instance_1):  #52 (line in Coconut source)
            return []  #52 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((item,)))  #53 (line in Coconut source)
        if _coconut.isinstance(item, _coconut.abc.Sequence) and not _coconut.isinstance(item, (_coconut.str, _coconut.bytes)) and _coconut.len(item) == 2:  #53 (line in Coconut source)
            key = item[0]  # pyright: ignore[reportGeneralTypeIssues]  #53 (line in Coconut source)
            value = item[1]  # pyright: ignore[reportGeneralTypeIssues]  #53 (line in Coconut source)
            return [(toQueryKey(key), toQueryValue(value)),]  #53 (line in Coconut source)


        raise _coconut.NotImplementedError  #49 (line in Coconut source)
else:  #49 (line in Coconut source)
    @_coconut_tco  #49 (line in Coconut source)
    @_coconut_match_params('1 item', {"item": 'T.Any', "return": '_coconut.typing.Sequence[QueryItem]'})  #49 (line in Coconut source)
    def _items(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #49 (line in Coconut source)

        def _coconut_mock_1(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #49 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #49 (line in Coconut source)
        while True:  #49 (line in Coconut source)
            _coconut_match_check_2 = False  # type: _coconut.bool  #49 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #49 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #49 (line in Coconut source)
            if not _coconut_match_check_2:  #51 (line in Coconut source)
                if _coconut_match_args_len == 1:  #51 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[0]  #51 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_12, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #51 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, Just, 'Just', 1)  # type: _coconut_matched_fields  #51 (line in Coconut source)
                        if _coconut_match_temp_13 is not None:  #51 (line in Coconut source)
                            _coconut_match_set_name_item = _coconut_match_temp_13[0]  #51 (line in Coconut source)
                            if not _coconut_match_kwargs:  #51 (line in Coconut source)
                                _coconut_match_check_2 = True  #51 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_13 is None:  #51 (line in Coconut source)
                            _coconut_match_check_2 = None  #51 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_12, Just, 'Just', 1, ())  #51 (line in Coconut source)
                if _coconut_match_check_2:  #51 (line in Coconut source)
                    item = _coconut_match_set_name_item  #51 (line in Coconut source)

                    try:  #51 (line in Coconut source)
                        _coconut_tre_check_0 = _items is _coconut_recursive_func_1  #51 (line in Coconut source)
                    except _coconut.NameError:  #51 (line in Coconut source)
                        _coconut_tre_check_0 = False  #51 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #51 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_1(item)  #51 (line in Coconut source)
                        continue  #51 (line in Coconut source)
                    else:  #51 (line in Coconut source)
                        return _coconut_tail_call_of(_items)(item)  #51 (line in Coconut source)


            if not _coconut_match_check_2:  #52 (line in Coconut source)
                if _coconut_match_args_len == 1:  #52 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[0]  #52 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_14, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #52 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_14, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #52 (line in Coconut source)
                        if _coconut_match_temp_15 is not None:  #52 (line in Coconut source)
                            if not _coconut_match_kwargs:  #52 (line in Coconut source)
                                _coconut_match_check_2 = True  #52 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_15 is None:  #52 (line in Coconut source)
                            _coconut_match_check_2 = None  #52 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_14, Nothing, 'Nothing', 0, ())  #52 (line in Coconut source)
                if _coconut_match_check_2:  #52 (line in Coconut source)

                    return []  #52 (line in Coconut source)

            if not _coconut_match_check_2:  #53 (line in Coconut source)
                if _coconut_match_args_len == 1:  #53 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[0]  #53 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list) or _coconut.isinstance(_coconut_match_temp_16, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_16, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_16) == 2):  #53 (line in Coconut source)
                        _coconut_match_set_name_key = _coconut_match_temp_16[0]  #53 (line in Coconut source)
                        _coconut_match_set_name_value = _coconut_match_temp_16[1]  #53 (line in Coconut source)
                        if not _coconut_match_kwargs:  #53 (line in Coconut source)
                            _coconut_match_check_2 = True  #53 (line in Coconut source)
                if _coconut_match_check_2:  #53 (line in Coconut source)
                    key = _coconut_match_set_name_key  #53 (line in Coconut source)
                    value = _coconut_match_set_name_value  #53 (line in Coconut source)
                    if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_16, _coconut.str_like_types)):  #53 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((key, value))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #53 (line in Coconut source)

                    return [(toQueryKey(key), toQueryValue(value)),]  #53 (line in Coconut source)



            if not _coconut_match_check_2:  #49 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _items', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_1)  #49 (line in Coconut source)
            return None  #49 (line in Coconut source)

    _coconut_recursive_func_1 = _items  #49 (line in Coconut source)



if TYPE_CHECKING:  #56 (line in Coconut source)
    @_coconut_tco  #56 (line in Coconut source)
    def toQuery(query: T.Any) -> Query:  #56 (line in Coconut source)
        """
    toQuery :: QueryLike a => a -> Query
    """  #56 (line in Coconut source)

        _coconut_case_query_0 = query  #61 (line in Coconut source)
        if (defines)(_coconut_case_query_0, "__toQuery__"):  #61 (line in Coconut source)
            return method(_coconut_case_query_0, "__toQuery__")()  #61 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(_abc.Mapping, _coconut.typing.cast(_abc.Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #62 (line in Coconut source)
        if _coconut.is_instance(query, _coconut_case_instance_2):  #62 (line in Coconut source)
            _coconut_case_query_1 = _coconut_sentinel  #62 (line in Coconut source)
            return toQuery(list(_coconut_case_query_1.items()))  #62 (line in Coconut source)
        _coconut_case_query_2 = _coconut_sentinel  #63 (line in Coconut source)
        return (  #63 (line in Coconut source)
            (list)(  #67 (line in Coconut source)
            (flatten)(  #66 (line in Coconut source)
            (map)(_items, _coconut_case_query_2))))  #65 (line in Coconut source)


else:  #56 (line in Coconut source)
    @_coconut_tco  #56 (line in Coconut source)
    @_coconut_match_params('0 query', {"query": 'T.Any', "return": 'Query'})  #56 (line in Coconut source)
    def toQuery(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #56 (line in Coconut source)
        """
    toQuery :: QueryLike a => a -> Query
    """  #56 (line in Coconut source)
        def _coconut_mock_2(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #56 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #56 (line in Coconut source)
        while True:  #56 (line in Coconut source)

            _coconut_match_check_3 = False  # type: _coconut.bool  #56 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #56 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #56 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #56 (line in Coconut source)
            if not _coconut_match_check_3:  #61 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #61 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("query" in _coconut_match_kwargs)):  #61 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("query")  #61 (line in Coconut source)
                    _coconut_match_set_name_query = _coconut_match_temp_17  #61 (line in Coconut source)
                    if not _coconut_match_kwargs:  #61 (line in Coconut source)
                        _coconut_match_check_3 = True  #61 (line in Coconut source)
                if _coconut_match_check_3:  #61 (line in Coconut source)
                    query = _coconut_match_set_name_query  #61 (line in Coconut source)
                    if (defines)(query, "__toQuery__"):  #61 (line in Coconut source)

                        return _coconut_tail_call_of(method(query, "__toQuery__"))()  #61 (line in Coconut source)
                    else:  #61 (line in Coconut source)
                        _coconut_match_check_3 = False  #61 (line in Coconut source)

            if not _coconut_match_check_3:  #62 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #62 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("query" in _coconut_match_kwargs)):  #62 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("query")  #62 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_18, _abc.Mapping):  #62 (line in Coconut source)
                        _coconut_match_set_name_query = _coconut_match_temp_18  #62 (line in Coconut source)
                        if not _coconut_match_kwargs:  #62 (line in Coconut source)
                            _coconut_match_check_3 = True  #62 (line in Coconut source)
                if _coconut_match_check_3:  #62 (line in Coconut source)
                    query = _coconut_match_set_name_query  #62 (line in Coconut source)

                    try:  #62 (line in Coconut source)
                        _coconut_tre_check_0 = toQuery is _coconut_recursive_func_2  #62 (line in Coconut source)
                    except _coconut.NameError:  #62 (line in Coconut source)
                        _coconut_tre_check_0 = False  #62 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #62 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_2(list(query.items()))  #62 (line in Coconut source)
                        continue  #62 (line in Coconut source)
                    else:  #62 (line in Coconut source)
                        return _coconut_tail_call_of(toQuery)(list(query.items()))  #62 (line in Coconut source)


            if not _coconut_match_check_3:  #63 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #63 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("query" in _coconut_match_kwargs)):  #63 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("query")  #63 (line in Coconut source)
                    _coconut_match_set_name_query = _coconut_match_temp_19  #63 (line in Coconut source)
                    if not _coconut_match_kwargs:  #63 (line in Coconut source)
                        _coconut_match_check_3 = True  #63 (line in Coconut source)
                if _coconut_match_check_3:  #63 (line in Coconut source)
                    query = _coconut_match_set_name_query  #63 (line in Coconut source)

                    return ((list)(  #67 (line in Coconut source)
                        (flatten)(  #66 (line in Coconut source)
                        (map)(_items, query))))  #65 (line in Coconut source)



            if _coconut_match_check_3 is False:  #56 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def toQuery', _coconut_match_args, _coconut_match_kwargs)  #56 (line in Coconut source)
            return None  #56 (line in Coconut source)

    _coconut_recursive_func_2 = toQuery  #56 (line in Coconut source)



__all__ = [  #71 (line in Coconut source)
    "toQueryKey",  #72 (line in Coconut source)
    "toQueryValue",  #73 (line in Coconut source)
    "toQuery"]  #74 (line in Coconut source)
