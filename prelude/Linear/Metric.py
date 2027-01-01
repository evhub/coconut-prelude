#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x6133d477

# Compiled with Coconut version 3.4.0-post_dev138
# This file was compiled from ../../prelude-source/Linear/Metric.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Linear.Metric: vectors that have a length.

    norm(V2(3.0, 4.0)) == 5.0
    dot(V3(1, 2, 3), V3(4, 5, 6)) == 32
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



if TYPE_CHECKING:  #8 (line in Coconut source)
    import typing as T  #8 (line in Coconut source)
else:  #8 (line in Coconut source)
    try:  #8 (line in Coconut source)
        T = _coconut.typing  #8 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #8 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #8 (line in Coconut source)

from prelude.base.foldable import toList  #10 (line in Coconut source)
from prelude.base.instances import defines  #11 (line in Coconut source)
from prelude.base.instances import method  #11 (line in Coconut source)
from prelude.base.num import sqrt  #12 (line in Coconut source)
from prelude.Data.Functor.Compose import Compose  #13 (line in Coconut source)
from prelude.Data.Functor.Product import Pair  #14 (line in Coconut source)
from prelude.Linear.Epsilon import nearZero  #15 (line in Coconut source)
from prelude.Linear.Internal import Vector  #16 (line in Coconut source)
from prelude.Linear.Vector import _over  #17 (line in Coconut source)
from prelude.Linear.Vector import liftI2  #17 (line in Coconut source)
from prelude.Linear.Vector import _coconut_op_U2a_U5e  #18 (line in Coconut source)
from prelude.Linear.Vector import _coconut_op_U5e_U2d_U5e  #18 (line in Coconut source)


if TYPE_CHECKING:  #21 (line in Coconut source)
    @_coconut_tco  #21 (line in Coconut source)
    def dot(u: T.Any, v: T.Any) -> T.Any:  #21 (line in Coconut source)
        """
    dot :: (Metric f, Num a) => f a -> f a -> a
    -- the inner product: the sum of the products of each pair of elements
    --  (for a type of your own that works in another way, define __dot__)
    """  #21 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Pair, 'Pair', 2)  # type: _coconut_matched_fields  #31 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Compose, 'Compose', 1)  # type: _coconut_matched_fields  #32 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Vector, _coconut.typing.cast(Vector, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #28 (line in Coconut source)
        if _coconut.is_instance(u, _coconut_case_instance_0):  #28 (line in Coconut source)
            _coconut_case_u_0 = u  #28 (line in Coconut source)
            return sum(map((_coconut.operator.mul), _coconut_case_u_0._elements(), _coconut_case_u_0._same(v)._elements()))  #28 (line in Coconut source)
        _coconut_case_u_1 = u  #29 (line in Coconut source)
        _coconut_case_v_0 = v  #29 (line in Coconut source)
        if (defines)(_coconut_case_u_1, "__dot__"):  #29 (line in Coconut source)
            return method(_coconut_case_u_1, "__dot__")(_coconut_case_v_0)  #29 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(complex, _coconut.typing.cast(complex, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #30 (line in Coconut source)
        if _coconut.is_instance(u, _coconut_case_instance_1):  #30 (line in Coconut source)
            _coconut_case_u_2 = _coconut_sentinel  #30 (line in Coconut source)
            return _coconut_case_u_2.real * v.real + _coconut_case_u_2.imag * v.imag  #30 (line in Coconut source)
        _coconut_case_item_0 = u  #31 (line in Coconut source)
        _coconut_case_item_1 = v  #31 (line in Coconut source)
        if _coconut.bool():  #31 (line in Coconut source)
            _coconut_case_u_3 = x = _coconut_sentinel  #31 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, Pair)  #31 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, Pair)  #31 (line in Coconut source)
            _coconut_case_v_1 = _coconut.data_fields_tuple(_coconut.fields_of(Pair)(_coconut_case_item_1))[0]  #31 (line in Coconut source)
            y = _coconut.data_fields_tuple(_coconut.fields_of(Pair)(_coconut_case_item_1))[1]  #31 (line in Coconut source)
            return dot(_coconut_case_u_3, _coconut_case_v_1) + dot(x, y)  #31 (line in Coconut source)
        _coconut_case_item_2 = u  #32 (line in Coconut source)
        _coconut_case_item_3 = v  #32 (line in Coconut source)
        if _coconut.bool():  #32 (line in Coconut source)
            _coconut_case_u_4 = _coconut_sentinel  #32 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, Compose)  #32 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, Compose)  #32 (line in Coconut source)
            _coconut_case_v_2 = _coconut.data_fields_tuple(_coconut.fields_of(Compose)(_coconut_case_item_3))[0]  #32 (line in Coconut source)
            return sum(toList(liftI2(dot, _coconut_case_u_4, _coconut_case_v_2)))  #32 (line in Coconut source)
        _coconut_case_u_5 = _coconut_case_v_3 = _coconut_sentinel  #33 (line in Coconut source)
        return sum(toList(liftI2((_coconut.operator.mul), _coconut_case_u_5, _coconut_case_v_3)))  #33 (line in Coconut source)


else:  #21 (line in Coconut source)
    @_coconut_tco  #21 (line in Coconut source)
    @_coconut_match_params('0 u, v', {"u": 'T.Any', "v": 'T.Any', "return": 'T.Any'})  #21 (line in Coconut source)
    def dot(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #21 (line in Coconut source)
        """
    dot :: (Metric f, Num a) => f a -> f a -> a
    -- the inner product: the sum of the products of each pair of elements
    --  (for a type of your own that works in another way, define __dot__)
    """  #21 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #21 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #21 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #21 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #21 (line in Coconut source)
        if not _coconut_match_check_0:  #28 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #28 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("u" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("v" in _coconut_match_kwargs)):  #28 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("u")  #28 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("v")  #28 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_0, Vector):  #28 (line in Coconut source)
                    _coconut_match_set_name_u = _coconut_match_temp_0  #28 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_1  #28 (line in Coconut source)
                    if not _coconut_match_kwargs:  #28 (line in Coconut source)
                        _coconut_match_check_0 = True  #28 (line in Coconut source)
            if _coconut_match_check_0:  #28 (line in Coconut source)
                u = _coconut_match_set_name_u  #28 (line in Coconut source)
                v = _coconut_match_set_name_v  #28 (line in Coconut source)

                return sum(map((_coconut.operator.mul), u._elements(), u._same(v)._elements()))  #28 (line in Coconut source)

        if not _coconut_match_check_0:  #29 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #29 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("u" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("v" in _coconut_match_kwargs)):  #29 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("u")  #29 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("v")  #29 (line in Coconut source)
                _coconut_match_set_name_u = _coconut_match_temp_2  #29 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_3  #29 (line in Coconut source)
                if not _coconut_match_kwargs:  #29 (line in Coconut source)
                    _coconut_match_check_0 = True  #29 (line in Coconut source)
            if _coconut_match_check_0:  #29 (line in Coconut source)
                u = _coconut_match_set_name_u  #29 (line in Coconut source)
                v = _coconut_match_set_name_v  #29 (line in Coconut source)
                if (defines)(u, "__dot__"):  #29 (line in Coconut source)

                    return _coconut_tail_call_of(method(u, "__dot__"))(v)  #29 (line in Coconut source)
                else:  #29 (line in Coconut source)
                    _coconut_match_check_0 = False  #29 (line in Coconut source)

        if not _coconut_match_check_0:  #30 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #30 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("u" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("v" in _coconut_match_kwargs)):  #30 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("u")  #30 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("v")  #30 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_4, complex):  #30 (line in Coconut source)
                    _coconut_match_set_name_u = _coconut_match_temp_4  #30 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_5  #30 (line in Coconut source)
                    if not _coconut_match_kwargs:  #30 (line in Coconut source)
                        _coconut_match_check_0 = True  #30 (line in Coconut source)
            if _coconut_match_check_0:  #30 (line in Coconut source)
                u = _coconut_match_set_name_u  #30 (line in Coconut source)
                v = _coconut_match_set_name_v  #30 (line in Coconut source)

                return u.real * v.real + u.imag * v.imag  #30 (line in Coconut source)

        if not _coconut_match_check_0:  #31 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #31 (line in Coconut source)
            if _coconut_match_args_len == 2:  #31 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #31 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1]  #31 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_6, Pair if TYPE_CHECKING or _coconut_type(Pair) is _coconut_type else _coconut_checkable(Pair))) and (_coconut.isinstance(_coconut_match_temp_7, Pair if TYPE_CHECKING or _coconut_type(Pair) is _coconut_type else _coconut_checkable(Pair))):  #31 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_6, Pair, 'Pair', 2)  # type: _coconut_matched_fields  #31 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_7, Pair, 'Pair', 2)  # type: _coconut_matched_fields  #31 (line in Coconut source)
                    if (_coconut_match_temp_8 is not None) and (_coconut_match_temp_9 is not None):  #31 (line in Coconut source)
                        _coconut_match_set_name_u = _coconut_match_temp_8[0]  #31 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_8[1]  #31 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_9[0]  #31 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_9[1]  #31 (line in Coconut source)
                        if not _coconut_match_kwargs:  #31 (line in Coconut source)
                            _coconut_match_check_0 = True  #31 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_8 is None:  #31 (line in Coconut source)
                        _coconut_match_check_0 = None  #31 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_6, Pair, 'Pair', 2, ())  #31 (line in Coconut source)
            if _coconut_match_check_0:  #31 (line in Coconut source)
                u = _coconut_match_set_name_u  #31 (line in Coconut source)
                x = _coconut_match_set_name_x  #31 (line in Coconut source)
                v = _coconut_match_set_name_v  #31 (line in Coconut source)
                y = _coconut_match_set_name_y  #31 (line in Coconut source)

                return dot(u, v) + dot(x, y)  #31 (line in Coconut source)

        if not _coconut_match_check_0:  #32 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #32 (line in Coconut source)
            if _coconut_match_args_len == 2:  #32 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #32 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1]  #32 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_10, Compose if TYPE_CHECKING or _coconut_type(Compose) is _coconut_type else _coconut_checkable(Compose))) and (_coconut.isinstance(_coconut_match_temp_11, Compose if TYPE_CHECKING or _coconut_type(Compose) is _coconut_type else _coconut_checkable(Compose))):  #32 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_10, Compose, 'Compose', 1)  # type: _coconut_matched_fields  #32 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_11, Compose, 'Compose', 1)  # type: _coconut_matched_fields  #32 (line in Coconut source)
                    if (_coconut_match_temp_12 is not None) and (_coconut_match_temp_13 is not None):  #32 (line in Coconut source)
                        _coconut_match_set_name_u = _coconut_match_temp_12[0]  #32 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_13[0]  #32 (line in Coconut source)
                        if not _coconut_match_kwargs:  #32 (line in Coconut source)
                            _coconut_match_check_0 = True  #32 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_12 is None:  #32 (line in Coconut source)
                        _coconut_match_check_0 = None  #32 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_10, Compose, 'Compose', 1, ())  #32 (line in Coconut source)
            if _coconut_match_check_0:  #32 (line in Coconut source)
                u = _coconut_match_set_name_u  #32 (line in Coconut source)
                v = _coconut_match_set_name_v  #32 (line in Coconut source)

                return sum(toList(liftI2(dot, u, v)))  #32 (line in Coconut source)

        if not _coconut_match_check_0:  #33 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #33 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("u" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("v" in _coconut_match_kwargs)):  #33 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("u")  #33 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("v")  #33 (line in Coconut source)
                _coconut_match_set_name_u = _coconut_match_temp_14  #33 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_15  #33 (line in Coconut source)
                if not _coconut_match_kwargs:  #33 (line in Coconut source)
                    _coconut_match_check_0 = True  #33 (line in Coconut source)
            if _coconut_match_check_0:  #33 (line in Coconut source)
                u = _coconut_match_set_name_u  #33 (line in Coconut source)
                v = _coconut_match_set_name_v  #33 (line in Coconut source)

                return sum(toList(liftI2((_coconut.operator.mul), u, v)))  #33 (line in Coconut source)



        if not _coconut_match_check_0:  #21 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def dot', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #21 (line in Coconut source)




@_coconut_tco  #36 (line in Coconut source)
def quadrance(v: T.Any) -> T.Any:  #36 (line in Coconut source)
    """
    quadrance :: (Metric f, Num a) => f a -> a
    -- the square of the length
    """  #40 (line in Coconut source)
    return _coconut_tail_call_of(dot)(v, v)  #41 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(quadrance)  #36 (line in Coconut source)


@_coconut_tco  #44 (line in Coconut source)
def qd(u: T.Any, v: T.Any) -> T.Any:  #44 (line in Coconut source)
    """
    qd :: (Metric f, Num a) => f a -> f a -> a
    -- the square of the distance between two
    """  #48 (line in Coconut source)
    return _coconut_tail_call_of(quadrance)((_coconut_op_U5e_U2d_U5e)(u, v))  #49 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(qd)  #44 (line in Coconut source)


@_coconut_tco  #52 (line in Coconut source)
def distance(u: T.Any, v: T.Any) -> T.Any:  #52 (line in Coconut source)
    """
    distance :: (Metric f, Floating a) => f a -> f a -> a
    """  #55 (line in Coconut source)
    return _coconut_tail_call_of(norm)((_coconut_op_U5e_U2d_U5e)(u, v))  #56 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(distance)  #52 (line in Coconut source)


@_coconut_tco  #59 (line in Coconut source)
def norm(v: T.Any) -> T.Any:  #59 (line in Coconut source)
    """
    norm :: (Metric f, Floating a) => f a -> a
    -- the length
    """  #63 (line in Coconut source)
    return _coconut_tail_call_of(sqrt)(quadrance(v))  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(norm)  #59 (line in Coconut source)


@_coconut_tco  #67 (line in Coconut source)
def signorm(v: T.Any) -> T.Any:  #67 (line in Coconut source)
    """
    signorm :: (Metric f, Floating a) => f a -> f a
    -- the vector of length 1 in the same direction
    """  #71 (line in Coconut source)
    _coconut_where_length_0 = norm(v)  #73 (line in Coconut source)


    return _coconut_tail_call_of(_over)((lambda x: x / _coconut_where_length_0), v)  #72 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(signorm)  #67 (line in Coconut source)


@_coconut_tco  #76 (line in Coconut source)
def normalize(v: T.Any) -> T.Any:  #76 (line in Coconut source)
    """
    normalize :: (Floating a, Metric f, Epsilon a) => f a -> f a
    -- signorm, except that a vector whose length is close to 0 or 1 is left as it is
    """  #80 (line in Coconut source)
    _coconut_where_size_0 = quadrance(v)  #82 (line in Coconut source)
    _coconut_where_length_1 = sqrt(_coconut_where_size_0)  #83 (line in Coconut source)


    if nearZero(_coconut_where_size_0) or nearZero(1 - _coconut_where_size_0):  #81 (line in Coconut source)
        return v  #81 (line in Coconut source)
    return _coconut_tail_call_of(_over)((lambda x: x / _coconut_where_length_1), v)  #81 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(normalize)  #76 (line in Coconut source)


@_coconut_tco  #86 (line in Coconut source)
def project(u: T.Any, v: T.Any) -> T.Any:  #86 (line in Coconut source)
    """
    project :: (Metric v, Fractional a) => v a -> v a -> v a
    -- the part of v that's along u
    """  #90 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U2a_U5e))((dot(v, u) / quadrance(u)), u)  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(project)  #86 (line in Coconut source)


__all__ = [  #94 (line in Coconut source)
    "dot", "quadrance", "qd", "distance", "norm", "signorm", "normalize", "project"]  #95 (line in Coconut source)
