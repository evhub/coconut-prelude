#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb85ec901

# Compiled with Coconut version 3.4.0-post_dev137
# This file was compiled from ../../../prelude-source/Control/Monad/Zip.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Monad.Zip: monads that can be zipped (lists, Maybe, Identity, and
types with a __mzipWith__(self, func, other) method).
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev137', '39', True)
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.instances import defines  #8 (line in Coconut source)
from prelude.base.instances import method  #8 (line in Coconut source)
from prelude.base.types import Maybe  #9 (line in Coconut source)
from prelude.base.types import Just  #9 (line in Coconut source)
from prelude.base.types import nothing  #9 (line in Coconut source)
from prelude.Data.Functor.Identity import Identity  #10 (line in Coconut source)
from prelude.base.classes import rebuild  #11 (line in Coconut source)


if TYPE_CHECKING:  #14 (line in Coconut source)
    @_coconut_tco  #14 (line in Coconut source)
    def mzipWith(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], xs: T.Any, ys: T.Any) -> T.Any:  #14 (line in Coconut source)
        """
    mzipWith :: MonadZip m => (a -> b -> c) -> m a -> m b -> m c
    """  #14 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #25 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Identity, 'Identity', 1)  # type: _coconut_matched_fields  #27 (line in Coconut source)
        _coconut_case_xs_0 = xs  #19 (line in Coconut source)
        _coconut_case_ys_0 = ys  #19 (line in Coconut source)
        if (defines)(_coconut_case_xs_0, "__mzipWith__"):  #23 (line in Coconut source)
            return method(_coconut_case_xs_0, "__mzipWith__")(func, _coconut_case_ys_0)  #24 (line in Coconut source)
        _coconut_case_item_0 = xs  #25 (line in Coconut source)
        _coconut_case_item_1 = ys  #25 (line in Coconut source)
        if _coconut.bool():  #25 (line in Coconut source)
            _coconut_case_x_0 = _coconut_sentinel  #25 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, Just)  #25 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, Just)  #25 (line in Coconut source)
            _coconut_case_y_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(_coconut_case_item_1))[0]  #25 (line in Coconut source)
            return Just(func(_coconut_case_x_0, _coconut_case_y_0))  #25 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Maybe, _coconut.typing.cast(Maybe, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #26 (line in Coconut source)
        if _coconut.is_instance(xs, _coconut_case_instance_0):  #26 (line in Coconut source)
            _coconut_case_xs_1 = _coconut_sentinel  #26 (line in Coconut source)
            return nothing  #26 (line in Coconut source)
        _coconut_case_item_2 = xs  #27 (line in Coconut source)
        _coconut_case_item_3 = ys  #27 (line in Coconut source)
        if _coconut.bool():  #27 (line in Coconut source)
            _coconut_case_x_1 = _coconut_sentinel  #27 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, Identity)  #27 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, Identity)  #27 (line in Coconut source)
            _coconut_case_y_1 = _coconut.data_fields_tuple(_coconut.fields_of(Identity)(_coconut_case_item_3))[0]  #27 (line in Coconut source)
            return Identity(func(_coconut_case_x_1, _coconut_case_y_1))  #27 (line in Coconut source)
        _coconut_case_item_4 = xs  #28 (line in Coconut source)
        if _coconut.bool():  #28 (line in Coconut source)
            _coconut_case_xs_2 = _coconut_case_ys_1 = _coconut_sentinel  #28 (line in Coconut source)
            return rebuild(  #28 (line in Coconut source)
                _coconut_case_xs_2, (func(x, y) for x, y in zip(_coconut_case_xs_2, _coconut_case_ys_1)))  #29 (line in Coconut source)
        _coconut_case_xs_3 = _coconut_case_ys_2 = _coconut_sentinel  #31 (line in Coconut source)
        return map(func, _coconut_case_xs_3, _coconut_case_ys_2)  #31 (line in Coconut source)


else:  #14 (line in Coconut source)
    @_coconut_tco  #14 (line in Coconut source)
    @_coconut_match_params('0 func, xs, ys', {"func": '_coconut.typing.Callable[[T.Any, T.Any], T.Any]', "xs": 'T.Any', "ys": 'T.Any', "return": 'T.Any'})  #14 (line in Coconut source)
    def mzipWith(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #14 (line in Coconut source)
        """
    mzipWith :: MonadZip m => (a -> b -> c) -> m a -> m b -> m c
    """  #14 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #14 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #14 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #14 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #14 (line in Coconut source)
        if not _coconut_match_check_0:  #19 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #19 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("ys" in _coconut_match_kwargs)):  #19 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #19 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #19 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("ys")  #19 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_0  #19 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_1  #19 (line in Coconut source)
                _coconut_match_set_name_ys = _coconut_match_temp_2  #19 (line in Coconut source)
                if not _coconut_match_kwargs:  #19 (line in Coconut source)
                    _coconut_match_check_0 = True  #19 (line in Coconut source)
            if _coconut_match_check_0:  #19 (line in Coconut source)
                func = _coconut_match_set_name_func  #19 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #19 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #19 (line in Coconut source)
                if (defines)(xs, "__mzipWith__"):  #23 (line in Coconut source)

                    return _coconut_tail_call_of(method(xs, "__mzipWith__"))(func, ys)  #24 (line in Coconut source)
                else:  #23 (line in Coconut source)
                    _coconut_match_check_0 = False  #19 (line in Coconut source)

        if not _coconut_match_check_0:  #25 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #25 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("func" not in _coconut_match_kwargs):  #25 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #25 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1]  #25 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[2]  #25 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_3, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))) and (_coconut.isinstance(_coconut_match_temp_4, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #25 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_3, Just, 'Just', 1)  # type: _coconut_matched_fields  #25 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_4, Just, 'Just', 1)  # type: _coconut_matched_fields  #25 (line in Coconut source)
                    if (_coconut_match_temp_5 is not None) and (_coconut_match_temp_6 is not None):  #25 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_5[0]  #25 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_6[0]  #25 (line in Coconut source)
                        if not _coconut_match_kwargs:  #25 (line in Coconut source)
                            _coconut_match_check_0 = True  #25 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #25 (line in Coconut source)
                        _coconut_match_check_0 = None  #25 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_3, Just, 'Just', 1, ())  #25 (line in Coconut source)
            if _coconut_match_check_0:  #25 (line in Coconut source)
                func = _coconut_match_set_name_func  #25 (line in Coconut source)
                x = _coconut_match_set_name_x  #25 (line in Coconut source)
                y = _coconut_match_set_name_y  #25 (line in Coconut source)

                return _coconut_tail_call_of(Just)(func(x, y))  #25 (line in Coconut source)

        if not _coconut_match_check_0:  #26 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #26 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("xs" not in _coconut_match_kwargs):  #26 (line in Coconut source)
                if (isinstance)(_coconut_match_args[1], Maybe):  #26 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_args[1]  #26 (line in Coconut source)
                    if not _coconut_match_kwargs:  #26 (line in Coconut source)
                        _coconut_match_check_0 = True  #26 (line in Coconut source)
            if _coconut_match_check_0:  #26 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #26 (line in Coconut source)

                return nothing  #26 (line in Coconut source)

        if not _coconut_match_check_0:  #27 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #27 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("func" not in _coconut_match_kwargs):  #27 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #27 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1]  #27 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[2]  #27 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_7, Identity if TYPE_CHECKING or _coconut_type(Identity) is _coconut_type else _coconut_checkable(Identity))) and (_coconut.isinstance(_coconut_match_temp_8, Identity if TYPE_CHECKING or _coconut_type(Identity) is _coconut_type else _coconut_checkable(Identity))):  #27 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_7, Identity, 'Identity', 1)  # type: _coconut_matched_fields  #27 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_8, Identity, 'Identity', 1)  # type: _coconut_matched_fields  #27 (line in Coconut source)
                    if (_coconut_match_temp_9 is not None) and (_coconut_match_temp_10 is not None):  #27 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_9[0]  #27 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_10[0]  #27 (line in Coconut source)
                        if not _coconut_match_kwargs:  #27 (line in Coconut source)
                            _coconut_match_check_0 = True  #27 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #27 (line in Coconut source)
                        _coconut_match_check_0 = None  #27 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_7, Identity, 'Identity', 1, ())  #27 (line in Coconut source)
            if _coconut_match_check_0:  #27 (line in Coconut source)
                func = _coconut_match_set_name_func  #27 (line in Coconut source)
                x = _coconut_match_set_name_x  #27 (line in Coconut source)
                y = _coconut_match_set_name_y  #27 (line in Coconut source)

                return _coconut_tail_call_of(Identity)(func(x, y))  #27 (line in Coconut source)

        if not _coconut_match_check_0:  #28 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #28 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("ys" in _coconut_match_kwargs)):  #28 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #28 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #28 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("ys")  #28 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_11  #28 (line in Coconut source)
                _coconut_match_set_name_ys = _coconut_match_temp_13  #28 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_12, (list, tuple, str)):  #28 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_12  #28 (line in Coconut source)
                    if not _coconut_match_kwargs:  #28 (line in Coconut source)
                        _coconut_match_check_0 = True  #28 (line in Coconut source)
            if _coconut_match_check_0:  #28 (line in Coconut source)
                func = _coconut_match_set_name_func  #28 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #28 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #28 (line in Coconut source)

                return _coconut_tail_call_of(rebuild)(  #28 (line in Coconut source)
                    xs, (func(x, y) for x, y in zip(xs, ys)))  #29 (line in Coconut source)

        if not _coconut_match_check_0:  #31 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #31 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("ys" in _coconut_match_kwargs)):  #31 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #31 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #31 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("ys")  #31 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_14  #31 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_15  #31 (line in Coconut source)
                _coconut_match_set_name_ys = _coconut_match_temp_16  #31 (line in Coconut source)
                if not _coconut_match_kwargs:  #31 (line in Coconut source)
                    _coconut_match_check_0 = True  #31 (line in Coconut source)
            if _coconut_match_check_0:  #31 (line in Coconut source)
                func = _coconut_match_set_name_func  #31 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #31 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #31 (line in Coconut source)

                return map(func, xs, ys)  #31 (line in Coconut source)



        if not _coconut_match_check_0:  #14 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def mzipWith', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #14 (line in Coconut source)




@_coconut_tco  #34 (line in Coconut source)
def mzip(xs: T.Any, ys: T.Any) -> T.Any:  #34 (line in Coconut source)
    """
    mzip :: MonadZip m => m a -> m b -> m (a, b)
    """  #37 (line in Coconut source)
    return _coconut_tail_call_of(mzipWith)(lambda x, y: (x, y), xs, ys)  #38 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mzip)  #34 (line in Coconut source)


def munzip(xys: T.Any) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #41 (line in Coconut source)
    """
    munzip :: MonadZip m => m (a, b) -> (m a, m b)
    """  #44 (line in Coconut source)
    from prelude.base.classes import fmap  #45 (line in Coconut source)
    return (fmap(_coconut.operator.itemgetter((0)), xys), fmap(_coconut.operator.itemgetter((1)), xys))  #46 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(munzip)  #41 (line in Coconut source)


__all__ = [  #49 (line in Coconut source)
    "mzipWith",  #50 (line in Coconut source)
    "mzip",  #51 (line in Coconut source)
    "munzip"]  #52 (line in Coconut source)
