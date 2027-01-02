#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa4e7b589

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../../prelude-source/Language/LSP/Protocol/Types/Common.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Language.LSP.Protocol.Types.Common: how the protocol's types are written as
JSON, and read from it.

A Structure's fields are found by its annotations: one that can be left out is
a Maybe, null is None, and a field that's named like one of Python's builtins
has a _ after its name, which its JSON doesn't. Where Haskell has a |? b, a
field is an A | B, without constructors.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-4])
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



import collections.abc as _abc  #11 (line in Coconut source)
if TYPE_CHECKING:  #12 (line in Coconut source)
    import typing as T  #12 (line in Coconut source)
else:  #12 (line in Coconut source)
    try:  #12 (line in Coconut source)
        T = _coconut.typing  #12 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #12 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #12 (line in Coconut source)
from enum import Enum  #13 (line in Coconut source)
from functools import lru_cache  #14 (line in Coconut source)

from prelude.base.types import Either  #16 (line in Coconut source)
from prelude.base.types import Just  #16 (line in Coconut source)
from prelude.base.types import Left  #16 (line in Coconut source)
from prelude.base.types import Maybe  #16 (line in Coconut source)
from prelude.base.types import Nothing  #16 (line in Coconut source)
from prelude.base.types import Right  #16 (line in Coconut source)
from prelude.base.types import either  #16 (line in Coconut source)
from prelude.base.types import nothing  #16 (line in Coconut source)
from prelude.Data.Aeson import Array  #26 (line in Coconut source)
from prelude.Data.Aeson import Bool  #26 (line in Coconut source)
from prelude.Data.Aeson import Null  #26 (line in Coconut source)
from prelude.Data.Aeson import Number  #26 (line in Coconut source)
from prelude.Data.Aeson import Object  #26 (line in Coconut source)
from prelude.Data.Aeson import String  #26 (line in Coconut source)
from prelude.Data.Aeson import Value  #26 (line in Coconut source)
from prelude.Data.Aeson import parseJSON  #26 (line in Coconut source)
from prelude.Data.Aeson import toJSON  #26 (line in Coconut source)
from prelude.typevars import TypeForm  #37 (line in Coconut source)
from prelude.util import field_types  #38 (line in Coconut source)
from prelude.util import type_parts  #38 (line in Coconut source)
from prelude.util import unalias  #38 (line in Coconut source)


class Structure():  #41 (line in Coconut source)
    """What the protocol's records have in common: their JSON."""  #42 (line in Coconut source)

    __slots__ = ()  #44 (line in Coconut source)
    __record_syntax__ = True  #45 (line in Coconut source)

    @_coconut_tco  #47 (line in Coconut source)
    def __toJSON__(self) -> Value:  #47 (line in Coconut source)
        return _coconut_tail_call_of(Object)({  #47 (line in Coconut source)
                _json_name(name): encoded(value.x if (isinstance)(value, Just) else value)  #49 (line in Coconut source)
                for name, value in T.cast(T.Any, self)._asdict().items()  #50 (line in Coconut source)
                if not (isinstance)(value, Nothing)})  #51 (line in Coconut source)


    @classmethod  #55 (line in Coconut source)
    @_coconut_tco  #56 (line in Coconut source)
    def __parseJSON__(cls, v: Value, *_args: T.Any) -> Either[str, T.Any]:  #56 (line in Coconut source)
        return _coconut_tail_call_of(parsed)(T.cast(T.Any, cls), v)  #57 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #57 (line in Coconut source)

def _json_name(name: str) -> str:  #60 (line in Coconut source)
    return name[:-1] if name.endswith("_") else name  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_json_name)  #60 (line in Coconut source)


if TYPE_CHECKING:  #63 (line in Coconut source)
    @_coconut_tco  #63 (line in Coconut source)
    def encoded(x: T.Any) -> Value:  #63 (line in Coconut source)
        """
    Any of the protocol's values, as JSON.
    """  #63 (line in Coconut source)

        _coconut_case_instance_0 = _coconut.instance_of(Value, _coconut.typing.cast(Value, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #68 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_0):  #68 (line in Coconut source)
            _coconut_case_x_0 = x  #68 (line in Coconut source)
            return _coconut_case_x_0  #68 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Structure, _coconut.typing.cast(Structure, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #69 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_1):  #69 (line in Coconut source)
            _coconut_case_x_1 = x  #69 (line in Coconut source)
            return _coconut_case_x_1.__toJSON__()  #69 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(Enum, _coconut.typing.cast(Enum, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #70 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_2):  #70 (line in Coconut source)
            _coconut_case_x_2 = x  #70 (line in Coconut source)
            return encoded(_coconut_case_x_2.value)  #70 (line in Coconut source)
        if _coconut.isinstance(x, str):  #71 (line in Coconut source)
            _coconut_case_x_3 = x  #71 (line in Coconut source)
            return String(_coconut_case_x_3)  #71 (line in Coconut source)
        _coconut_case_x_4 = x  #72 (line in Coconut source)
        if (_coconut_in)(type(_coconut_case_x_4), (list, tuple)):  #72 (line in Coconut source)
            return Array(tuple(map(encoded, _coconut_case_x_4)))  #72 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(_abc.Mapping, _coconut.typing.cast(_abc.Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #73 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_3):  #73 (line in Coconut source)
            _coconut_case_x_5 = _coconut_sentinel  #73 (line in Coconut source)
            return Object({_encoded_key(k): encoded(y) for k, y in _coconut_case_x_5.items()})  #74 (line in Coconut source)
        _coconut_case_x_6 = _coconut_sentinel  #75 (line in Coconut source)
        return toJSON(_coconut_case_x_6)  #75 (line in Coconut source)


else:  #63 (line in Coconut source)
    @_coconut_tco  #63 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'Value'})  #63 (line in Coconut source)
    def encoded(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #63 (line in Coconut source)
        """
    Any of the protocol's values, as JSON.
    """  #63 (line in Coconut source)
        while True:  #63 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #63 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #63 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #63 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #63 (line in Coconut source)
            if not _coconut_match_check_0:  #68 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #68 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #68 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #68 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_0, Value):  #68 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_0  #68 (line in Coconut source)
                        if not _coconut_match_kwargs:  #68 (line in Coconut source)
                            _coconut_match_check_0 = True  #68 (line in Coconut source)
                if _coconut_match_check_0:  #68 (line in Coconut source)
                    x = _coconut_match_set_name_x  #68 (line in Coconut source)

                    return x  #68 (line in Coconut source)

            if not _coconut_match_check_0:  #69 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #69 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #69 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #69 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_1, Structure):  #69 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_1  #69 (line in Coconut source)
                        if not _coconut_match_kwargs:  #69 (line in Coconut source)
                            _coconut_match_check_0 = True  #69 (line in Coconut source)
                if _coconut_match_check_0:  #69 (line in Coconut source)
                    x = _coconut_match_set_name_x  #69 (line in Coconut source)

                    return _coconut_tail_call_of(x.__toJSON__)()  #69 (line in Coconut source)

            if not _coconut_match_check_0:  #70 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #70 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #70 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #70 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_2, Enum):  #70 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_2  #70 (line in Coconut source)
                        if not _coconut_match_kwargs:  #70 (line in Coconut source)
                            _coconut_match_check_0 = True  #70 (line in Coconut source)
                if _coconut_match_check_0:  #70 (line in Coconut source)
                    x = _coconut_match_set_name_x  #70 (line in Coconut source)

                    try:  #70 (line in Coconut source)
                        _coconut_tre_check_0 = encoded is _coconut_recursive_func_0  #70 (line in Coconut source)
                    except _coconut.NameError:  #70 (line in Coconut source)
                        _coconut_tre_check_0 = False  #70 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #70 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (x.value,), {}  #70 (line in Coconut source)
                        continue  #70 (line in Coconut source)
                    else:  #70 (line in Coconut source)
                        return _coconut_tail_call_of(encoded)(x.value)  #70 (line in Coconut source)


            if not _coconut_match_check_0:  #71 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #71 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #71 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #71 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_3, str):  #71 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_3  #71 (line in Coconut source)
                        if not _coconut_match_kwargs:  #71 (line in Coconut source)
                            _coconut_match_check_0 = True  #71 (line in Coconut source)
                if _coconut_match_check_0:  #71 (line in Coconut source)
                    x = _coconut_match_set_name_x  #71 (line in Coconut source)

                    return _coconut_tail_call_of(String)(x)  #71 (line in Coconut source)

            if not _coconut_match_check_0:  #72 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #72 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #72 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #72 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_4  #72 (line in Coconut source)
                    if not _coconut_match_kwargs:  #72 (line in Coconut source)
                        _coconut_match_check_0 = True  #72 (line in Coconut source)
                if _coconut_match_check_0:  #72 (line in Coconut source)
                    x = _coconut_match_set_name_x  #72 (line in Coconut source)
                    if (_coconut_in)(type(x), (list, tuple)):  #72 (line in Coconut source)

                        return _coconut_tail_call_of(Array)(tuple(map(encoded, x)))  #72 (line in Coconut source)
                    else:  #72 (line in Coconut source)
                        _coconut_match_check_0 = False  #72 (line in Coconut source)

            if not _coconut_match_check_0:  #73 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #73 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #73 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #73 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_5, _abc.Mapping):  #73 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_5  #73 (line in Coconut source)
                        if not _coconut_match_kwargs:  #73 (line in Coconut source)
                            _coconut_match_check_0 = True  #73 (line in Coconut source)
                if _coconut_match_check_0:  #73 (line in Coconut source)
                    x = _coconut_match_set_name_x  #73 (line in Coconut source)

                    return _coconut_tail_call_of(Object)({_encoded_key(k): encoded(y) for k, y in x.items()})  #74 (line in Coconut source)

            if not _coconut_match_check_0:  #75 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #75 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #75 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #75 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_6  #75 (line in Coconut source)
                    if not _coconut_match_kwargs:  #75 (line in Coconut source)
                        _coconut_match_check_0 = True  #75 (line in Coconut source)
                if _coconut_match_check_0:  #75 (line in Coconut source)
                    x = _coconut_match_set_name_x  #75 (line in Coconut source)

                    return _coconut_tail_call_of(toJSON)(x)  #75 (line in Coconut source)



            if _coconut_match_check_0 is False:  #63 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def encoded', _coconut_match_args, _coconut_match_kwargs)  #63 (line in Coconut source)
            return None  #63 (line in Coconut source)

    _coconut_recursive_func_0 = encoded  #63 (line in Coconut source)



@_coconut_tco  #78 (line in Coconut source)
def _encoded_key(k: T.Any) -> str:  #78 (line in Coconut source)
    if (_coconut.isinstance)(k, str):  #78 (line in Coconut source)
        return k  #78 (line in Coconut source)
    return _coconut_tail_call_of(k.__toJSONKey__)()  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_encoded_key)  #78 (line in Coconut source)


class _Mismatch(Exception):  #81 (line in Coconut source)
    """What was wrong with some JSON, after the keys and indices that lead to it."""  #82 (line in Coconut source)


def _expected(what: str, v: Value) -> T.NoReturn:  #85 (line in Coconut source)
    raise _Mismatch(f"expected {what}, but encountered {type(v).__name__}")  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_expected)  #85 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #89 (line in Coconut source)

def _at(path: str, decode: _coconut.typing.Callable[[Value], _coconut_typevar_A_0], v: Value) -> _coconut_typevar_A_0:  #89 (line in Coconut source)
    try:  #90 (line in Coconut source)
        return decode(v)  #91 (line in Coconut source)
    except _Mismatch as problem:  #92 (line in Coconut source)
        (_coconut_raise)(_Mismatch(path + _after_path(str(problem))))  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_at)  #89 (line in Coconut source)


def _after_path(msg: str) -> str:  #96 (line in Coconut source)
    return msg if msg.startswith((".", "[")) else ": " + msg  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_after_path)  #96 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #99 (line in Coconut source)

@_coconut_tco  #100 (line in Coconut source)
def parsed(tp: TypeForm[_coconut_typevar_A_1], v: Value) -> Either[str, _coconut_typevar_A_1]:  #99 (line in Coconut source)
    """parseJSON, for any of the protocol's types."""  #100 (line in Coconut source)
    try:  #101 (line in Coconut source)
        return Right(decoder(tp)(v))  #102 (line in Coconut source)
    except _Mismatch as problem:  #103 (line in Coconut source)
        return _coconut_tail_call_of(Left)(str(problem))  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parsed)  #99 (line in Coconut source)


@lru_cache(maxsize=None)  #107 (line in Coconut source)
@_coconut_tco  #108 (line in Coconut source)
@_coconut_lazy_annotated  #108 (line in Coconut source)
def decoder(tp: T.Any) -> _coconut.typing.Callable[[Value], T.Any]:  #108 (line in Coconut source)
    """
    A function that reads JSON as a type, or raises a _Mismatch.
    """  #111 (line in Coconut source)
    return _coconut_tail_call_of(_decoder)(unalias(tp), *type_parts(tp))  #112 (line in Coconut source)



if TYPE_CHECKING:  #115 (line in Coconut source)
    def _decoder(tp: T.Any, origin: T.Any, args: T.Tuple[T.Any, ...]) -> _coconut.typing.Callable[[Value], T.Any]:  #115 (line in Coconut source)

        _coconut_case_item_0 = origin  #117 (line in Coconut source)
        if _coconut.bool():  #117 (line in Coconut source)
            return _coconut_partial(_union, tuple(map(decoder, args)))  #117 (line in Coconut source)
        _coconut_case_item_1 = origin  #118 (line in Coconut source)
        if _coconut.bool():  #118 (line in Coconut source)
            return _coconut_partial(_literal, args)  #118 (line in Coconut source)
        _coconut_case_tp_0 = tp  #119 (line in Coconut source)
        if (_coconut_in)(_coconut_case_tp_0, _PLAIN):  #119 (line in Coconut source)
            return _PLAIN[_coconut_case_tp_0]  #119 (line in Coconut source)
        _coconut_case_origin_0 = origin  #120 (line in Coconut source)
        if (_coconut_in)(_coconut_case_origin_0, _MAPPINGS):  #120 (line in Coconut source)
            return _coconut_partial(_mapping, *args)  #120 (line in Coconut source)
        _coconut_case_origin_1 = _coconut_sentinel  #121 (line in Coconut source)
        if (_coconut_in)(_coconut_case_origin_1, _SEQUENCES):  #121 (line in Coconut source)
            return _coconut_partial(_sequence, decoder(args[0]))  #121 (line in Coconut source)
        _coconut_case_item_2 = origin  #122 (line in Coconut source)
        if _coconut.bool():  #122 (line in Coconut source)
            return _coconut_partial(_pieces, tuple(map(decoder, args)))  #122 (line in Coconut source)
        _coconut_case_item_3 = tp  #123 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(type, _coconut.typing.cast(type, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #123 (line in Coconut source)
        if _coconut.bool():  #123 (line in Coconut source)
            _coconut_case_tp_1 = _coconut_sentinel  #123 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_3, _coconut_case_instance_4)  #123 (line in Coconut source)
            if _coconut.issubclass(_coconut_case_tp_1, Structure):  #123 (line in Coconut source)
                return _coconut_partial(_structure, _coconut_case_tp_1)  #123 (line in Coconut source)
        _coconut_case_item_4 = tp  #124 (line in Coconut source)
        _coconut_case_instance_5 = _coconut.instance_of(type, _coconut.typing.cast(type, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #124 (line in Coconut source)
        if _coconut.bool():  #124 (line in Coconut source)
            _coconut_case_tp_2 = _coconut_sentinel  #124 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_4, _coconut_case_instance_5)  #124 (line in Coconut source)
            if issubclass(_coconut_case_tp_2, Enum):  #124 (line in Coconut source)
                return _coconut_partial(_member, _coconut_case_tp_2.__name__, {member.value: member for member in _coconut_case_tp_2})  #125 (line in Coconut source)
        _coconut_case_tp_3 = _coconut_sentinel  #126 (line in Coconut source)
        return _coconut_partial(_other, _coconut_case_tp_3)  #126 (line in Coconut source)


else:  #115 (line in Coconut source)
    @_coconut_match_params('0 tp, origin, args', {"tp": 'T.Any', "origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "return": '_coconut.typing.Callable[[Value], T.Any]'})  #115 (line in Coconut source)
    def _decoder(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #115 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #115 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #115 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #115 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #115 (line in Coconut source)
        if not _coconut_match_check_1:  #117 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #117 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)):  #117 (line in Coconut source)
                if _coconut_match_args[1] == (T.Union):  #117 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #117 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_7  #117 (line in Coconut source)
                    if not _coconut_match_kwargs:  #117 (line in Coconut source)
                        _coconut_match_check_1 = True  #117 (line in Coconut source)
            if _coconut_match_check_1:  #117 (line in Coconut source)
                args = _coconut_match_set_name_args  #117 (line in Coconut source)

                return _coconut_partial(_union, tuple(map(decoder, args)))  #117 (line in Coconut source)

        if not _coconut_match_check_1:  #118 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #118 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)):  #118 (line in Coconut source)
                if _coconut_match_args[1] == (T.Literal):  #118 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #118 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_8  #118 (line in Coconut source)
                    if not _coconut_match_kwargs:  #118 (line in Coconut source)
                        _coconut_match_check_1 = True  #118 (line in Coconut source)
            if _coconut_match_check_1:  #118 (line in Coconut source)
                args = _coconut_match_set_name_args  #118 (line in Coconut source)

                return _coconut_partial(_literal, args)  #118 (line in Coconut source)

        if not _coconut_match_check_1:  #119 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #119 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("tp" not in _coconut_match_kwargs):  #119 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[0]  #119 (line in Coconut source)
                if not _coconut_match_kwargs:  #119 (line in Coconut source)
                    _coconut_match_check_1 = True  #119 (line in Coconut source)
            if _coconut_match_check_1:  #119 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #119 (line in Coconut source)
                if (_coconut_in)(tp, _PLAIN):  #119 (line in Coconut source)

                    return _PLAIN[tp]  #119 (line in Coconut source)
                else:  #119 (line in Coconut source)
                    _coconut_match_check_1 = False  #119 (line in Coconut source)

        if not _coconut_match_check_1:  #120 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #120 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)):  #120 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("origin")  #120 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #120 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_9  #120 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_10  #120 (line in Coconut source)
                if not _coconut_match_kwargs:  #120 (line in Coconut source)
                    _coconut_match_check_1 = True  #120 (line in Coconut source)
            if _coconut_match_check_1:  #120 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #120 (line in Coconut source)
                args = _coconut_match_set_name_args  #120 (line in Coconut source)
                if (_coconut_in)(origin, _MAPPINGS):  #120 (line in Coconut source)

                    return _coconut_partial(_mapping, *args)  #120 (line in Coconut source)
                else:  #120 (line in Coconut source)
                    _coconut_match_check_1 = False  #120 (line in Coconut source)

        if not _coconut_match_check_1:  #121 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #121 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)):  #121 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("origin")  #121 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #121 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_11  #121 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_12  #121 (line in Coconut source)
                if not _coconut_match_kwargs:  #121 (line in Coconut source)
                    _coconut_match_check_1 = True  #121 (line in Coconut source)
            if _coconut_match_check_1:  #121 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #121 (line in Coconut source)
                args = _coconut_match_set_name_args  #121 (line in Coconut source)
                if (_coconut_in)(origin, _SEQUENCES):  #121 (line in Coconut source)

                    return _coconut_partial(_sequence, decoder(args[0]))  #121 (line in Coconut source)
                else:  #121 (line in Coconut source)
                    _coconut_match_check_1 = False  #121 (line in Coconut source)

        if not _coconut_match_check_1:  #122 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #122 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)):  #122 (line in Coconut source)
                if _coconut_match_args[1] == (tuple):  #122 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #122 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_13  #122 (line in Coconut source)
                    if not _coconut_match_kwargs:  #122 (line in Coconut source)
                        _coconut_match_check_1 = True  #122 (line in Coconut source)
            if _coconut_match_check_1:  #122 (line in Coconut source)
                args = _coconut_match_set_name_args  #122 (line in Coconut source)

                return _coconut_partial(_pieces, tuple(map(decoder, args)))  #122 (line in Coconut source)

        if not _coconut_match_check_1:  #123 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #123 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("tp" not in _coconut_match_kwargs):  #123 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_args[0], type):  #123 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_args[0]  #123 (line in Coconut source)
                    if not _coconut_match_kwargs:  #123 (line in Coconut source)
                        _coconut_match_check_1 = True  #123 (line in Coconut source)
            if _coconut_match_check_1:  #123 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #123 (line in Coconut source)
                if _coconut.issubclass(tp, Structure):  #123 (line in Coconut source)

                    return _coconut_partial(_structure, tp)  #123 (line in Coconut source)
                else:  #123 (line in Coconut source)
                    _coconut_match_check_1 = False  #123 (line in Coconut source)

        if not _coconut_match_check_1:  #124 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #124 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("tp" not in _coconut_match_kwargs):  #124 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_args[0], type):  #124 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_args[0]  #124 (line in Coconut source)
                    if not _coconut_match_kwargs:  #124 (line in Coconut source)
                        _coconut_match_check_1 = True  #124 (line in Coconut source)
            if _coconut_match_check_1:  #124 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #124 (line in Coconut source)
                if issubclass(tp, Enum):  #124 (line in Coconut source)

                    return _coconut_partial(_member, tp.__name__, {member.value: member for member in tp})  #125 (line in Coconut source)
                else:  #124 (line in Coconut source)
                    _coconut_match_check_1 = False  #124 (line in Coconut source)

        if not _coconut_match_check_1:  #126 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #126 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("tp" not in _coconut_match_kwargs):  #126 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[0]  #126 (line in Coconut source)
                if not _coconut_match_kwargs:  #126 (line in Coconut source)
                    _coconut_match_check_1 = True  #126 (line in Coconut source)
            if _coconut_match_check_1:  #126 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #126 (line in Coconut source)

                return _coconut_partial(_other, tp)  #126 (line in Coconut source)



        if _coconut_match_check_1 is False:  #115 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _decoder', _coconut_match_args, _coconut_match_kwargs)  #115 (line in Coconut source)




@_coconut_tco  #129 (line in Coconut source)
def _text(v: Value) -> str:  #129 (line in Coconut source)
    if (isinstance)(v, String):  #129 (line in Coconut source)
        return v.text  #129 (line in Coconut source)
    return _coconut_tail_call_of(_expected)("String", v)  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_text)  #129 (line in Coconut source)


@_coconut_tco  #132 (line in Coconut source)
def _boolean(v: Value) -> bool:  #132 (line in Coconut source)
    if (isinstance)(v, Bool):  #132 (line in Coconut source)
        return v.b  #132 (line in Coconut source)
    return _coconut_tail_call_of(_expected)("Boolean", v)  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_boolean)  #132 (line in Coconut source)


@_coconut_tco  #135 (line in Coconut source)
def _nothing_there(v: Value) -> None:  #135 (line in Coconut source)
    if (isinstance)(v, Null):  #136 (line in Coconut source)
        return None  #136 (line in Coconut source)
    return _coconut_tail_call_of(_expected)("Null", v)  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_nothing_there)  #135 (line in Coconut source)


@_coconut_tco  #139 (line in Coconut source)
def _whole(v: Value) -> int:  #139 (line in Coconut source)
    if (isinstance)(v, Number) and v.n == int(v.n):  #141 (line in Coconut source)
        return int(v.n)  #141 (line in Coconut source)
    return _coconut_tail_call_of(_expected)("a whole Number", v)  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_whole)  #139 (line in Coconut source)


@_coconut_tco  #146 (line in Coconut source)
def _decimal(v: Value) -> float:  #146 (line in Coconut source)
    if (isinstance)(v, Number):  #147 (line in Coconut source)
        return float(v.n)  #147 (line in Coconut source)
    return _coconut_tail_call_of(_expected)("Number", v)  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_decimal)  #146 (line in Coconut source)


_PLAIN: T.Mapping[T.Any, _coconut.typing.Callable[[Value], T.Any]] = _coconut_frozendict({T.Any: ident,  #150 (line in Coconut source)
    Value: ident,  #152 (line in Coconut source)
    str: _text,  #153 (line in Coconut source)
    bool: _boolean,  #154 (line in Coconut source)
    int: _whole,  #155 (line in Coconut source)
    float: _decimal,  #156 (line in Coconut source)
    None: _nothing_there,  #157 (line in Coconut source)
    type(None): _nothing_there})  #158 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #150 (line in Coconut source)
_MAPPINGS = (_abc.Mapping, dict)  #160 (line in Coconut source)
_SEQUENCES = (_abc.Sequence, list)  #161 (line in Coconut source)


@_coconut_tco  #164 (line in Coconut source)
def _literal(values: T.Tuple[T.Any, ...], v: Value) -> T.Any:  #164 (line in Coconut source)
    if (isinstance)(v, String) and v.text in values:  #166 (line in Coconut source)
        return v.text  #166 (line in Coconut source)
    return _coconut_tail_call_of(_expected)(" or ".join(_coconut.map(repr, values)), v)  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_literal)  #164 (line in Coconut source)


@_coconut_tco  #171 (line in Coconut source)
def _member(name: str, members: T.Mapping[T.Any, T.Any], v: Value) -> T.Any:  #171 (line in Coconut source)
    raw = v.text if (isinstance)(v, String) else v.n if (isinstance)(v, Number) else None  #172 (line in Coconut source)
    if raw in members:  #173 (line in Coconut source)
        return members[raw]  #173 (line in Coconut source)
    return _coconut_tail_call_of(_expected)(name, v)  #173 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_member)  #171 (line in Coconut source)


@_coconut_tco  #176 (line in Coconut source)
def _sequence(decode: _coconut.typing.Callable[[Value], T.Any], v: Value) -> T.List[T.Any]:  #176 (line in Coconut source)
    if (isinstance)(v, Array):  #178 (line in Coconut source)
        return [_at(f"[{i}]", decode, elem) for i, elem in enumerate(v.elems)]  #177 (line in Coconut source)
    return _coconut_tail_call_of(_expected)("Array", v)  #179 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sequence)  #176 (line in Coconut source)


@_coconut_tco  #183 (line in Coconut source)
def _pieces(decoders: _coconut.typing.Sequence[(_coconut.typing.Callable[[Value], T.Any])], v: Value) -> T.Tuple[T.Any, ...]:  #183 (line in Coconut source)
    if (isinstance)(v, Array) and len(v.elems) == len(decoders):  #188 (line in Coconut source)
        return tuple(  #184 (line in Coconut source)
                (_at(f"[{i}]", decode, elem)  #185 (line in Coconut source)
                for i, (decode, elem) in enumerate(zip(decoders, v.elems))))  #186 (line in Coconut source)
    return _coconut_tail_call_of(_expected)(f"an Array of {len(decoders)}", v)  #189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pieces)  #183 (line in Coconut source)


@_coconut_tco  #193 (line in Coconut source)
def _mapping(key: T.Any, value: T.Any, v: Value) -> T.Mapping[T.Any, T.Any]:  #193 (line in Coconut source)
    if (isinstance)(v, Object):  #200 (line in Coconut source)
        return _coconut_tail_call_of(frozendict)({  #194 (line in Coconut source)
                    k if key is str else key(k): _at("." + k, decoder(value), item)  #196 (line in Coconut source)
                    for k, item in v.items.items()})  #197 (line in Coconut source)
    return _coconut_tail_call_of(_expected)("Object", v)  #201 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mapping)  #193 (line in Coconut source)


@_coconut_tco  #205 (line in Coconut source)
def _other(tp: T.Any, v: Value) -> T.Any:  #205 (line in Coconut source)
    return _coconut_tail_call_of(either)(lambda msg: (_coconut_raise)(_Mismatch(msg)), ident, parseJSON(tp, v))  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_other)  #205 (line in Coconut source)


@_coconut_tco  #209 (line in Coconut source)
def _union(decoders: _coconut.typing.Sequence[(_coconut.typing.Callable[[Value], T.Any])], v: Value) -> T.Any:  #209 (line in Coconut source)
    """
    What the JSON is of a union's types. If it's several of them, it's the
    one that has more of its keys, or else the first.
    """  #213 (line in Coconut source)
    _coconut_where_found_0 = [  #221 (line in Coconut source)
        attempt.result  #222 (line in Coconut source)
        for attempt in map(_coconut_complex_partial(safe_call, {1: v}, 2, ()), decoders)  #223 (line in Coconut source)
        if attempt.error is None]  #224 (line in Coconut source)


    if not _coconut_where_found_0:  #215 (line in Coconut source)
        return _coconut_tail_call_of(_expected)("one of several types", v)  #215 (line in Coconut source)
    return _coconut_where_found_0[0] if len(_coconut_where_found_0) == 1 else reduce(_closer, _coconut_where_found_0)  #218 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_union)  #209 (line in Coconut source)


def _closer(x: T.Any, y: T.Any) -> T.Any:  #228 (line in Coconut source)
    return y if _keys(x) < _keys(y) else x  #229 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_closer)  #228 (line in Coconut source)


def _keys(x: T.Any) -> T.FrozenSet[str]:  #232 (line in Coconut source)
    return (frozenset(  #233 (line in Coconut source)
            (name  #234 (line in Coconut source)
            for name, value in T.cast(T.Any, x)._asdict().items()  #235 (line in Coconut source)
            if not (isinstance)(value, Nothing)))  #236 (line in Coconut source)
        if (_coconut.isinstance)(x, Structure)  #238 (line in Coconut source)
        else frozenset())  #239 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_keys)  #232 (line in Coconut source)


@_coconut_tco  #243 (line in Coconut source)
def _structure(cls: T.Any, v: Value) -> T.Any:  #243 (line in Coconut source)
    _coconut_where_items_0 = v.items if (isinstance)(v, Object) else _coconut_frozendict()  #248 (line in Coconut source)


    if (isinstance)(v, Object):  #245 (line in Coconut source)
        return _coconut_tail_call_of(cls)(*[read(_coconut_where_items_0) for read in _readers(cls)])  #244 (line in Coconut source)
    return _coconut_tail_call_of(_expected)(cls.__name__ + ", an Object", v)  #246 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_structure)  #243 (line in Coconut source)


@lru_cache(maxsize=None)  #251 (line in Coconut source)
@_coconut_lazy_annotated  #252 (line in Coconut source)
def _readers(cls: T.Any) -> _coconut.typing.Sequence[(_coconut.typing.Callable[[T.Mapping[str, Value]], T.Any])]:  #252 (line in Coconut source)
    """What reads each field of a structure from its JSON."""  #253 (line in Coconut source)
    return [_reader(_json_name(name), *type_parts(tp)) for name, tp in field_types(cls).items()]  #254 (line in Coconut source)



if TYPE_CHECKING:  #257 (line in Coconut source)
    def _reader(key: str, origin: T.Any, args: T.Tuple[T.Any, ...]) -> _coconut.typing.Callable[[T.Mapping[str, Value]], T.Any]:  #257 (line in Coconut source)

        _coconut_case_item_5 = origin  #263 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #263 (line in Coconut source)
        _coconut_case_item_6 = args  #263 (line in Coconut source)
        if _coconut.bool():  #263 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_6, _coconut.abc.Sequence)  #263 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_6) == 1  #263 (line in Coconut source)
            tp = _coconut_case_item_6[0]  # pyright: ignore[reportGeneralTypeIssues]  #263 (line in Coconut source)
            return _coconut_partial(_optional, key, decoder(tp))  #263 (line in Coconut source)
        _coconut_case_item_7 = origin  #264 (line in Coconut source)
        if _coconut.bool():  #264 (line in Coconut source)
            return _coconut_partial(_required, key, decoder(None))  #264 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #265 (line in Coconut source)
        if _coconut.isinstance(args, _coconut.abc.Sequence) and _coconut.len(args) == 0:  #265 (line in Coconut source)
            return _coconut_partial(_required, key, decoder(origin))  #265 (line in Coconut source)
        return _coconut_partial(_required, key, decoder(origin[args]))  #266 (line in Coconut source)


else:  #257 (line in Coconut source)
    @_coconut_match_params('0 key, origin, args', {"key": 'str', "origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "return": '_coconut.typing.Callable[[T.Mapping[str, Value]], T.Any]'})  #257 (line in Coconut source)
    def _reader(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #257 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #257 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #257 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #257 (line in Coconut source)
        if not _coconut_match_check_2:  #263 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("key" not in _coconut_match_kwargs):  #263 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_args[0]  #263 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[2]  #263 (line in Coconut source)
                if (_coconut_match_args[1] == (Maybe)) and ((_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list) or _coconut.isinstance(_coconut_match_temp_14, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_14, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_14) == 1):  #263 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_14[0]  #263 (line in Coconut source)
                    if not _coconut_match_kwargs:  #263 (line in Coconut source)
                        _coconut_match_check_2 = True  #263 (line in Coconut source)
            if _coconut_match_check_2:  #263 (line in Coconut source)
                key = _coconut_match_set_name_key  #263 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #263 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_14, _coconut.str_like_types)):  #263 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(key, ==(Maybe), (tp,))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #263 (line in Coconut source)

                return _coconut_partial(_optional, key, decoder(tp))  #263 (line in Coconut source)

        if not _coconut_match_check_2:  #264 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("key" not in _coconut_match_kwargs):  #264 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_args[0]  #264 (line in Coconut source)
                if _coconut_match_args[1] == (None):  #264 (line in Coconut source)
                    if not _coconut_match_kwargs:  #264 (line in Coconut source)
                        _coconut_match_check_2 = True  #264 (line in Coconut source)
            if _coconut_match_check_2:  #264 (line in Coconut source)
                key = _coconut_match_set_name_key  #264 (line in Coconut source)

                return _coconut_partial(_required, key, decoder(None))  #264 (line in Coconut source)

        if not _coconut_match_check_2:  #265 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("key" not in _coconut_match_kwargs) and ("origin" not in _coconut_match_kwargs):  #265 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_args[0]  #265 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[1]  #265 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[2]  #265 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list) or _coconut.isinstance(_coconut_match_temp_15, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_15, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_15) == 0):  #265 (line in Coconut source)
                    if not _coconut_match_kwargs:  #265 (line in Coconut source)
                        _coconut_match_check_2 = True  #265 (line in Coconut source)
            if _coconut_match_check_2:  #265 (line in Coconut source)
                key = _coconut_match_set_name_key  #265 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #265 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_15, _coconut.str_like_types)):  #265 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(key, origin, ())\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #265 (line in Coconut source)

                return _coconut_partial(_required, key, decoder(origin))  #265 (line in Coconut source)

        if not _coconut_match_check_2:  #266 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("key" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("args" in _coconut_match_kwargs)):  #266 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("key")  #266 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("origin")  #266 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("args")  #266 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_16  #266 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_17  #266 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_18  #266 (line in Coconut source)
                if not _coconut_match_kwargs:  #266 (line in Coconut source)
                    _coconut_match_check_2 = True  #266 (line in Coconut source)
            if _coconut_match_check_2:  #266 (line in Coconut source)
                key = _coconut_match_set_name_key  #266 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #266 (line in Coconut source)
                args = _coconut_match_set_name_args  #266 (line in Coconut source)

                return _coconut_partial(_required, key, decoder(origin[args]))  #266 (line in Coconut source)



        if _coconut_match_check_2 is False:  #257 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _reader', _coconut_match_args, _coconut_match_kwargs)  #257 (line in Coconut source)




@_coconut_tco  #269 (line in Coconut source)
def _required(key: str, decode: _coconut.typing.Callable[[Value], T.Any], items: T.Mapping[str, Value]) -> T.Any:  #269 (line in Coconut source)
    if key in items:  #272 (line in Coconut source)
        return _coconut_tail_call_of(_at)("." + key, decode, items[key])  #271 (line in Coconut source)
    (  #270 (line in Coconut source)
        _coconut_raise)(_Mismatch(f'key "{key}" not found'))  #273 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_required)  #269 (line in Coconut source)


if TYPE_CHECKING:  #277 (line in Coconut source)
    @_coconut_tco  #277 (line in Coconut source)
    def _optional(key: str, decode: _coconut.typing.Callable[[Value], T.Any], items: T.Mapping[str, Value]) -> Maybe[T.Any]:  #277 (line in Coconut source)
        """A field that can be left out, or null, unless null is one of its values."""  #277 (line in Coconut source)

        if (_coconut_not_in)(key, items):  #284 (line in Coconut source)
            return nothing  #284 (line in Coconut source)
        if (isinstance)(items[key], Null):  #285 (line in Coconut source)
            _coconut_where_attempt_0 = safe_call(decode, items[key])  #287 (line in Coconut source)
            return nothing if _coconut_where_attempt_0.error is not None else Just(_coconut_where_attempt_0.result)  #286 (line in Coconut source)

        return Just(_at("." + key, decode, items[key]))  #288 (line in Coconut source)


else:  #277 (line in Coconut source)
    @_coconut_tco  #277 (line in Coconut source)
    @_coconut_match_params('0 key, decode, items', {"key": 'str', "decode": '_coconut.typing.Callable[[Value], T.Any]', "items": 'T.Mapping[str, Value]', "return": 'Maybe[T.Any]'})  #277 (line in Coconut source)
    def _optional(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #277 (line in Coconut source)
        """A field that can be left out, or null, unless null is one of its values."""  #277 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #277 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #277 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #277 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #277 (line in Coconut source)
        if not _coconut_match_check_3:  #284 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #284 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("key" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("items" in _coconut_match_kwargs)):  #284 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_args[0]  #284 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("items")  #284 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_match_temp_19  #284 (line in Coconut source)
                if not _coconut_match_kwargs:  #284 (line in Coconut source)
                    _coconut_match_check_3 = True  #284 (line in Coconut source)
            if _coconut_match_check_3:  #284 (line in Coconut source)
                key = _coconut_match_set_name_key  #284 (line in Coconut source)
                items = _coconut_match_set_name_items  #284 (line in Coconut source)
                if (_coconut_not_in)(key, items):  #284 (line in Coconut source)

                    return nothing  #284 (line in Coconut source)
                else:  #284 (line in Coconut source)
                    _coconut_match_check_3 = False  #284 (line in Coconut source)

        if not _coconut_match_check_3:  #285 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #285 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("key" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("decode" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("items" in _coconut_match_kwargs)):  #285 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("key")  #285 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("decode")  #285 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("items")  #285 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_20  #285 (line in Coconut source)
                _coconut_match_set_name_decode = _coconut_match_temp_21  #285 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_match_temp_22  #285 (line in Coconut source)
                if not _coconut_match_kwargs:  #285 (line in Coconut source)
                    _coconut_match_check_3 = True  #285 (line in Coconut source)
            if _coconut_match_check_3:  #285 (line in Coconut source)
                key = _coconut_match_set_name_key  #285 (line in Coconut source)
                decode = _coconut_match_set_name_decode  #285 (line in Coconut source)
                items = _coconut_match_set_name_items  #285 (line in Coconut source)
                if (isinstance)(items[key], Null):  #285 (line in Coconut source)

                    _coconut_where_attempt_0 = safe_call(decode, items[key])  #287 (line in Coconut source)
                    if _coconut_where_attempt_0.error is not None:  #286 (line in Coconut source)
                        return nothing  #286 (line in Coconut source)
                    return _coconut_tail_call_of(Just)(_coconut_where_attempt_0.result)  #286 (line in Coconut source)

                else:  #285 (line in Coconut source)
                    _coconut_match_check_3 = False  #285 (line in Coconut source)

        if not _coconut_match_check_3:  #288 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #288 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("key" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("decode" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("items" in _coconut_match_kwargs)):  #288 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("key")  #288 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("decode")  #288 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("items")  #288 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_23  #288 (line in Coconut source)
                _coconut_match_set_name_decode = _coconut_match_temp_24  #288 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_match_temp_25  #288 (line in Coconut source)
                if not _coconut_match_kwargs:  #288 (line in Coconut source)
                    _coconut_match_check_3 = True  #288 (line in Coconut source)
            if _coconut_match_check_3:  #288 (line in Coconut source)
                key = _coconut_match_set_name_key  #288 (line in Coconut source)
                decode = _coconut_match_set_name_decode  #288 (line in Coconut source)
                items = _coconut_match_set_name_items  #288 (line in Coconut source)

                return _coconut_tail_call_of(Just)(_at("." + key, decode, items[key]))  #288 (line in Coconut source)



        if _coconut_match_check_3 is False:  #277 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _optional', _coconut_match_args, _coconut_match_kwargs)  #277 (line in Coconut source)




__all__ = [  #291 (line in Coconut source)
    "decoder",  #292 (line in Coconut source)
    "encoded",  #293 (line in Coconut source)
    "parsed",  #294 (line in Coconut source)
    "Structure"]  #295 (line in Coconut source)
