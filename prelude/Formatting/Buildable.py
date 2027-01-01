#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xfa07eaf9

# Compiled with Coconut version 3.4.0-post_dev138
# This file was compiled from ../../prelude-source/Formatting/Buildable.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Formatting.Buildable: values that have a text for people to read, which is
what formats use for a value of any type.

It's what str gives for most types, but a list is written without spaces, and
Nothing as nothing at all. Give a type of your own a __build__(self) -> str
method (or, for somebody else's type, declare one with @instance).
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev138', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-1])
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



import datetime as _datetime  #10 (line in Coconut source)
if TYPE_CHECKING:  #11 (line in Coconut source)
    import typing as T  #11 (line in Coconut source)
else:  #11 (line in Coconut source)
    try:  #11 (line in Coconut source)
        T = _coconut.typing  #11 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #11 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #11 (line in Coconut source)
from fractions import Fraction as _Fraction  #12 (line in Coconut source)

from prelude.base.instances import defines  #14 (line in Coconut source)
from prelude.base.instances import method  #14 (line in Coconut source)
from prelude.base.show import show  #15 (line in Coconut source)
from prelude.base.types import Just  #16 (line in Coconut source)
from prelude.base.types import Nothing  #16 (line in Coconut source)


if TYPE_CHECKING:  #19 (line in Coconut source)
    @_coconut_tco  #19 (line in Coconut source)
    def build(x: T.Any) -> str:  #19 (line in Coconut source)
        """
    build :: Buildable a => a -> Builder
    """  #19 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #26 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #27 (line in Coconut source)
        if _coconut.isinstance(x, str):  #24 (line in Coconut source)
            _coconut_case_x_0 = x  #24 (line in Coconut source)
            return _coconut_case_x_0  #24 (line in Coconut source)
        _coconut_case_x_1 = x  #25 (line in Coconut source)
        if (defines)(_coconut_case_x_1, "__build__"):  #25 (line in Coconut source)
            return method(_coconut_case_x_1, "__build__")()  #25 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #26 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_0):  #26 (line in Coconut source)
            return ""  #26 (line in Coconut source)
        if _coconut.isinstance(x, Just):  #27 (line in Coconut source)
            _coconut_case_x_2 = _coconut_sentinel  #27 (line in Coconut source)
            return build(_coconut_case_x_2)  #27 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(_Fraction, _coconut.typing.cast(_Fraction, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #28 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_1):  #28 (line in Coconut source)
            _coconut_case_x_3 = _coconut_sentinel  #28 (line in Coconut source)
            return f"{_coconut_case_x_3.numerator}/{_coconut_case_x_3.denominator}"  #28 (line in Coconut source)
        _coconut_case_item_0 = x  #29 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(_datetime.date, _coconut.typing.cast(_datetime.date, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #29 (line in Coconut source)
        if _coconut.bool():  #31 (line in Coconut source)
            _coconut_case_x_4 = _coconut_sentinel  #29 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_0, _coconut_case_instance_2)  #31 (line in Coconut source)
            if not (isinstance)(_coconut_case_x_4, _datetime.datetime):  #31 (line in Coconut source)
                return _coconut_case_x_4.isoformat()  #32 (line in Coconut source)
        if _coconut.isinstance(x, list):  #33 (line in Coconut source)
            _coconut_case_x_5 = _coconut_sentinel  #33 (line in Coconut source)
            return "[" + ",".join(map(build, _coconut_case_x_5)) + "]"  #33 (line in Coconut source)
        _coconut_case_item_1 = x  #34 (line in Coconut source)
        if _coconut.bool():  #34 (line in Coconut source)
            _coconut_case_x_6 = _coconut_sentinel  #34 (line in Coconut source)
            return show(_coconut_case_x_6)  #34 (line in Coconut source)
        _coconut_case_x_7 = _coconut_sentinel  #35 (line in Coconut source)
        return show(_coconut_case_x_7) if (defines)(_coconut_case_x_7, "__show__") else str(_coconut_case_x_7)  #35 (line in Coconut source)


else:  #19 (line in Coconut source)
    @_coconut_tco  #19 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'str'})  #19 (line in Coconut source)
    def build(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #19 (line in Coconut source)
        """
    build :: Buildable a => a -> Builder
    """  #19 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #19 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #19 (line in Coconut source)
        while True:  #19 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #19 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #19 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #19 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #19 (line in Coconut source)
            if not _coconut_match_check_0:  #24 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #24 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #24 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #24 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_0, str):  #24 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_0  #24 (line in Coconut source)
                        if not _coconut_match_kwargs:  #24 (line in Coconut source)
                            _coconut_match_check_0 = True  #24 (line in Coconut source)
                if _coconut_match_check_0:  #24 (line in Coconut source)
                    x = _coconut_match_set_name_x  #24 (line in Coconut source)

                    return x  #24 (line in Coconut source)

            if not _coconut_match_check_0:  #25 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #25 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #25 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #25 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_1  #25 (line in Coconut source)
                    if not _coconut_match_kwargs:  #25 (line in Coconut source)
                        _coconut_match_check_0 = True  #25 (line in Coconut source)
                if _coconut_match_check_0:  #25 (line in Coconut source)
                    x = _coconut_match_set_name_x  #25 (line in Coconut source)
                    if (defines)(x, "__build__"):  #25 (line in Coconut source)

                        return _coconut_tail_call_of(method(x, "__build__"))()  #25 (line in Coconut source)
                    else:  #25 (line in Coconut source)
                        _coconut_match_check_0 = False  #25 (line in Coconut source)

            if not _coconut_match_check_0:  #26 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #26 (line in Coconut source)
                if _coconut_match_args_len == 1:  #26 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #26 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #26 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #26 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #26 (line in Coconut source)
                            if not _coconut_match_kwargs:  #26 (line in Coconut source)
                                _coconut_match_check_0 = True  #26 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #26 (line in Coconut source)
                            _coconut_match_check_0 = None  #26 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_2, Nothing, 'Nothing', 0, ())  #26 (line in Coconut source)
                if _coconut_match_check_0:  #26 (line in Coconut source)

                    return ""  #26 (line in Coconut source)

            if not _coconut_match_check_0:  #27 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #27 (line in Coconut source)
                if _coconut_match_args_len == 1:  #27 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #27 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_4, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #27 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Just, 'Just', 1)  # type: _coconut_matched_fields  #27 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #27 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_5[0]  #27 (line in Coconut source)
                            if not _coconut_match_kwargs:  #27 (line in Coconut source)
                                _coconut_match_check_0 = True  #27 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #27 (line in Coconut source)
                            _coconut_match_check_0 = None  #27 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_4, Just, 'Just', 1, ())  #27 (line in Coconut source)
                if _coconut_match_check_0:  #27 (line in Coconut source)
                    x = _coconut_match_set_name_x  #27 (line in Coconut source)

                    try:  #27 (line in Coconut source)
                        _coconut_tre_check_0 = build is _coconut_recursive_func_0  #27 (line in Coconut source)
                    except _coconut.NameError:  #27 (line in Coconut source)
                        _coconut_tre_check_0 = False  #27 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #27 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(x)  #27 (line in Coconut source)
                        continue  #27 (line in Coconut source)
                    else:  #27 (line in Coconut source)
                        return _coconut_tail_call_of(build)(x)  #27 (line in Coconut source)


            if not _coconut_match_check_0:  #28 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #28 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #28 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #28 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_6, _Fraction):  #28 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_6  #28 (line in Coconut source)
                        if not _coconut_match_kwargs:  #28 (line in Coconut source)
                            _coconut_match_check_0 = True  #28 (line in Coconut source)
                if _coconut_match_check_0:  #28 (line in Coconut source)
                    x = _coconut_match_set_name_x  #28 (line in Coconut source)

                    return f"{x.numerator}/{x.denominator}"  #28 (line in Coconut source)

            if not _coconut_match_check_0:  #29 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #29 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #29 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #29 (line in Coconut source)
                    if (isinstance)(  #29 (line in Coconut source)
                        _coconut_match_temp_7, _datetime.date):  #30 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_7  #29 (line in Coconut source)
                        if not _coconut_match_kwargs:  #29 (line in Coconut source)
                            _coconut_match_check_0 = True  #29 (line in Coconut source)
                if _coconut_match_check_0:  #29 (line in Coconut source)
                    x = _coconut_match_set_name_x  #29 (line in Coconut source)
                    if not (isinstance)(x, _datetime.datetime):  #31 (line in Coconut source)

                        return _coconut_tail_call_of(x.isoformat)()  #32 (line in Coconut source)
                    else:  #31 (line in Coconut source)
                        _coconut_match_check_0 = False  #29 (line in Coconut source)

            if not _coconut_match_check_0:  #33 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #33 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #33 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #33 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_8, list):  #33 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_8  #33 (line in Coconut source)
                        if not _coconut_match_kwargs:  #33 (line in Coconut source)
                            _coconut_match_check_0 = True  #33 (line in Coconut source)
                if _coconut_match_check_0:  #33 (line in Coconut source)
                    x = _coconut_match_set_name_x  #33 (line in Coconut source)

                    return "[" + ",".join(map(build, x)) + "]"  #33 (line in Coconut source)

            if not _coconut_match_check_0:  #34 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #34 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #34 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #34 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_9, (int, float)):  #34 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_9  #34 (line in Coconut source)
                        if not _coconut_match_kwargs:  #34 (line in Coconut source)
                            _coconut_match_check_0 = True  #34 (line in Coconut source)
                if _coconut_match_check_0:  #34 (line in Coconut source)
                    x = _coconut_match_set_name_x  #34 (line in Coconut source)

                    return _coconut_tail_call_of(show)(x)  #34 (line in Coconut source)

            if not _coconut_match_check_0:  #35 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #35 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #35 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #35 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_10  #35 (line in Coconut source)
                    if not _coconut_match_kwargs:  #35 (line in Coconut source)
                        _coconut_match_check_0 = True  #35 (line in Coconut source)
                if _coconut_match_check_0:  #35 (line in Coconut source)
                    x = _coconut_match_set_name_x  #35 (line in Coconut source)

                    if (defines)(x, "__show__"):  #35 (line in Coconut source)
                        return _coconut_tail_call_of(show)(x)  #35 (line in Coconut source)
                    return str(x)  #35 (line in Coconut source)



            if not _coconut_match_check_0:  #19 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def build', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #19 (line in Coconut source)
            return None  #19 (line in Coconut source)

    _coconut_recursive_func_0 = build  #19 (line in Coconut source)



__all__ = [  #38 (line in Coconut source)
    "build",]  #39 (line in Coconut source)
