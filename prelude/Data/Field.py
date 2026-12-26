#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x1f95d42b

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/Data/Field.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Field: exact division, in any Field (see Data.Euclidean): fractional
numbers, complex numbers, and Mod2.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
from fractions import Fraction as _Fraction  #7 (line in Coconut source)

from prelude.base.classes import Polymorphic  #9 (line in Coconut source)
from prelude.base.classes import ByType  #9 (line in Coconut source)
from prelude.base.classes import Deferred  #9 (line in Coconut source)
from prelude.base.classes import asTypeOf  #9 (line in Coconut source)
from prelude.Data.Euclidean import Field  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Data.Euclidean import quot  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Data.Semiring import fromInteger  #11 (line in Coconut source)
from prelude.Data.Semiring import one  #11 (line in Coconut source)


if TYPE_CHECKING:  #14 (line in Coconut source)
    @_coconut_tco  #14 (line in Coconut source)
    def divide(x: T.Any, y: T.Any) -> T.Any:  #14 (line in Coconut source)
        """
    divide :: Field a => a -> a -> a
    divide = (/)
    """  #14 (line in Coconut source)

        _coconut_case_item_0 = x  #20 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #20 (line in Coconut source)
        _coconut_case_item_1 = y  #20 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #20 (line in Coconut source)
        if _coconut.bool():  #20 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_0, _coconut_case_instance_0)  #20 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_1, _coconut_case_instance_1)  #20 (line in Coconut source)
            _coconut_case_x_0 = _coconut_case_item_0  #20 (line in Coconut source)
            _coconut_case_y_0 = _coconut_case_item_1  #20 (line in Coconut source)
            return ByType(  #20 (line in Coconut source)
                "divide", lambda example: divide((asTypeOf)(_coconut_case_x_0, example), (asTypeOf)(_coconut_case_y_0, example)))  #21 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #23 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_2):  #23 (line in Coconut source)
            _coconut_case_y_1 = _coconut_sentinel  #23 (line in Coconut source)
            _coconut_case_x_1 = x  #23 (line in Coconut source)
            return quot((asTypeOf)(_coconut_case_x_1, _coconut_case_y_1), _coconut_case_y_1)  #23 (line in Coconut source)
        return quot(x, (asTypeOf)(y, x))  #24 (line in Coconut source)


else:  #14 (line in Coconut source)
    @_coconut_tco  #14 (line in Coconut source)
    @_coconut_match_params('0 x, y', {"x": 'T.Any', "y": 'T.Any', "return": 'T.Any'})  #14 (line in Coconut source)
    def divide(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #14 (line in Coconut source)
        """
    divide :: Field a => a -> a -> a
    divide = (/)
    """  #14 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #14 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #14 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #14 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #14 (line in Coconut source)
        if not _coconut_match_check_0:  #20 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #20 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #20 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #20 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #20 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_0, Polymorphic):  #20 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_0  #20 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_1, Polymorphic):  #20 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_1  #20 (line in Coconut source)
                        if not _coconut_match_kwargs:  #20 (line in Coconut source)
                            _coconut_match_check_0 = True  #20 (line in Coconut source)
            if _coconut_match_check_0:  #20 (line in Coconut source)
                x = _coconut_match_set_name_x  #20 (line in Coconut source)
                y = _coconut_match_set_name_y  #20 (line in Coconut source)

                return _coconut_tail_call_of(ByType)(  #20 (line in Coconut source)
                    "divide", lambda example: divide((asTypeOf)(x, example), (asTypeOf)(y, example)))  #21 (line in Coconut source)

        if not _coconut_match_check_0:  #23 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #23 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #23 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #23 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #23 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_2, Polymorphic):  #23 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_2  #23 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_3  #23 (line in Coconut source)
                    if not _coconut_match_kwargs:  #23 (line in Coconut source)
                        _coconut_match_check_0 = True  #23 (line in Coconut source)
            if _coconut_match_check_0:  #23 (line in Coconut source)
                x = _coconut_match_set_name_x  #23 (line in Coconut source)
                y = _coconut_match_set_name_y  #23 (line in Coconut source)

                return _coconut_tail_call_of(quot)((asTypeOf)(x, y), y)  #23 (line in Coconut source)

        if not _coconut_match_check_0:  #24 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #24 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #24 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #24 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #24 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_4  #24 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_5  #24 (line in Coconut source)
                if not _coconut_match_kwargs:  #24 (line in Coconut source)
                    _coconut_match_check_0 = True  #24 (line in Coconut source)
            if _coconut_match_check_0:  #24 (line in Coconut source)
                x = _coconut_match_set_name_x  #24 (line in Coconut source)
                y = _coconut_match_set_name_y  #24 (line in Coconut source)

                return _coconut_tail_call_of(quot)(x, (asTypeOf)(y, x))  #24 (line in Coconut source)



        if _coconut_match_check_0 is False:  #14 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def divide', _coconut_match_args, _coconut_match_kwargs)  #14 (line in Coconut source)




if TYPE_CHECKING:  #27 (line in Coconut source)
    @_coconut_tco  #27 (line in Coconut source)
    def recip(x: T.Any) -> T.Any:  #27 (line in Coconut source)
        """
    recip :: Field a => a -> a
    """  #27 (line in Coconut source)

        _coconut_case_instance_3 = _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #32 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_3):  #32 (line in Coconut source)
            _coconut_case_x_2 = x  #32 (line in Coconut source)
            return Deferred(_coconut_case_x_2, recip)  #32 (line in Coconut source)
        return divide(one, x)  #33 (line in Coconut source)


else:  #27 (line in Coconut source)
    @_coconut_tco  #27 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'T.Any'})  #27 (line in Coconut source)
    def recip(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #27 (line in Coconut source)
        """
    recip :: Field a => a -> a
    """  #27 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #27 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #27 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #27 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #27 (line in Coconut source)
        if not _coconut_match_check_1:  #32 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #32 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #32 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #32 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_6, Polymorphic):  #32 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_6  #32 (line in Coconut source)
                    if not _coconut_match_kwargs:  #32 (line in Coconut source)
                        _coconut_match_check_1 = True  #32 (line in Coconut source)
            if _coconut_match_check_1:  #32 (line in Coconut source)
                x = _coconut_match_set_name_x  #32 (line in Coconut source)

                return _coconut_tail_call_of(Deferred)(x, recip)  #32 (line in Coconut source)

        if not _coconut_match_check_1:  #33 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #33 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #33 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #33 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_7  #33 (line in Coconut source)
                if not _coconut_match_kwargs:  #33 (line in Coconut source)
                    _coconut_match_check_1 = True  #33 (line in Coconut source)
            if _coconut_match_check_1:  #33 (line in Coconut source)
                x = _coconut_match_set_name_x  #33 (line in Coconut source)

                return _coconut_tail_call_of(divide)(one, x)  #33 (line in Coconut source)



        if _coconut_match_check_1 is False:  #27 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def recip', _coconut_match_args, _coconut_match_kwargs)  #27 (line in Coconut source)




@_coconut_tco  #36 (line in Coconut source)
def fromRational(x: _coconut.typing.Union[_Fraction, int]) -> T.Any:  #36 (line in Coconut source)
    """
    fromRational :: Field a => Rational -> a
    """  #39 (line in Coconut source)
    _coconut_where_r_0 = _Fraction(x)  #41 (line in Coconut source)


    return _coconut_tail_call_of(divide)(fromInteger(_coconut_where_r_0.numerator), fromInteger(_coconut_where_r_0.denominator))  #40 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromRational)  #36 (line in Coconut source)


__all__ = ["Field", "divide", "fromRational", "recip"]  #44 (line in Coconut source)
