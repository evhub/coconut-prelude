#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf6bff42b

# Compiled with Coconut version 3.4.0-post_dev137
# This file was compiled from ../../prelude-source/Data/Copointed.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Copointed (the pointed package): getting a value out of a structure that
always has one.

    copoint(NonEmpty(1, [2])) == 1
    copoint(("key", 5)) == 5
    copoint(Compose(Identity(Sum(1)))) == 1
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev137', '39', True)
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



if TYPE_CHECKING:  #10 (line in Coconut source)
    import typing as T  #10 (line in Coconut source)
else:  #10 (line in Coconut source)
    try:  #10 (line in Coconut source)
        T = _coconut.typing  #10 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #10 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #10 (line in Coconut source)

from prelude.base.classes import _is_plain_tuple  #12 (line in Coconut source)
from prelude.base.instances import defines  #13 (line in Coconut source)
from prelude.base.instances import method  #13 (line in Coconut source)
from prelude.base.newtype import Newtype  #14 (line in Coconut source)
from prelude.Control.Applicative.Backwards import Backwards  #15 (line in Coconut source)
from prelude.Control.Comonad import extract  #16 (line in Coconut source)
from prelude.Data.Functor.Compose import Compose  #17 (line in Coconut source)
from prelude.Data.Functor.Reverse import Reverse  #18 (line in Coconut source)
from prelude.Data.Functor.Sum import InL  #19 (line in Coconut source)
from prelude.Data.Functor.Sum import InR  #19 (line in Coconut source)


if TYPE_CHECKING:  #22 (line in Coconut source)
    @_coconut_tco  #22 (line in Coconut source)
    def copoint(xs: T.Any) -> T.Any:  #22 (line in Coconut source)
        """
    copoint :: Copointed p => p a -> a
    -- for a type of your own that isn't a Comonad, define a __copoint__ method
    """  #22 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Compose, 'Compose', 1)  # type: _coconut_matched_fields  #30 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, InL, 'InL', 1)  # type: _coconut_matched_fields  #31 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, InR, 'InR', 1)  # type: _coconut_matched_fields  #31 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Backwards, 'Backwards', 1)  # type: _coconut_matched_fields  #31 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Reverse, 'Reverse', 1)  # type: _coconut_matched_fields  #31 (line in Coconut source)
        _coconut_case_xs_0 = xs  #28 (line in Coconut source)
        if (defines)(_coconut_case_xs_0, "__copoint__"):  #28 (line in Coconut source)
            return method(_coconut_case_xs_0, "__copoint__")()  #28 (line in Coconut source)
        _coconut_case_xs_1 = _coconut_sentinel  #29 (line in Coconut source)
        if (defines)(_coconut_case_xs_1, "__extract__"):  #29 (line in Coconut source)
            return extract(_coconut_case_xs_1)  #29 (line in Coconut source)
        if _coconut.isinstance(xs, Compose):  #30 (line in Coconut source)
            _coconut_case_xs_2 = _coconut_sentinel  #30 (line in Coconut source)
            return copoint(copoint(_coconut_case_xs_2))  #30 (line in Coconut source)
        if (_coconut.isinstance(xs, InL) or _coconut.isinstance(xs, InR) or _coconut.isinstance(xs, Backwards) or _coconut.isinstance(xs, Reverse)):  #31 (line in Coconut source)
            _coconut_case_xs_3 = _coconut_sentinel  #31 (line in Coconut source)
            return copoint(_coconut_case_xs_3)  #31 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Newtype, _coconut.typing.cast(Newtype, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #32 (line in Coconut source)
        if _coconut.is_instance(xs, _coconut_case_instance_0):  #32 (line in Coconut source)
            x = xs  #32 (line in Coconut source)
            return x.unwrap()  #32 (line in Coconut source)
        _coconut_case_xs_4 = xs  #33 (line in Coconut source)
        if _is_plain_tuple(_coconut_case_xs_4) and _coconut_case_xs_4:  #33 (line in Coconut source)
            return _coconut_case_xs_4[-1]  #33 (line in Coconut source)
        return extract(xs)  #34 (line in Coconut source)


else:  #22 (line in Coconut source)
    @_coconut_tco  #22 (line in Coconut source)
    @_coconut_match_params('0 xs', {"xs": 'T.Any', "return": 'T.Any'})  #22 (line in Coconut source)
    def copoint(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #22 (line in Coconut source)
        """
    copoint :: Copointed p => p a -> a
    -- for a type of your own that isn't a Comonad, define a __copoint__ method
    """  #22 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #22 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #22 (line in Coconut source)
        while True:  #22 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #22 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #22 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #22 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #22 (line in Coconut source)
            if not _coconut_match_check_0:  #28 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #28 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)):  #28 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #28 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_0  #28 (line in Coconut source)
                    if not _coconut_match_kwargs:  #28 (line in Coconut source)
                        _coconut_match_check_0 = True  #28 (line in Coconut source)
                if _coconut_match_check_0:  #28 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #28 (line in Coconut source)
                    if (defines)(xs, "__copoint__"):  #28 (line in Coconut source)

                        return _coconut_tail_call_of(method(xs, "__copoint__"))()  #28 (line in Coconut source)
                    else:  #28 (line in Coconut source)
                        _coconut_match_check_0 = False  #28 (line in Coconut source)

            if not _coconut_match_check_0:  #29 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #29 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)):  #29 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #29 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_1  #29 (line in Coconut source)
                    if not _coconut_match_kwargs:  #29 (line in Coconut source)
                        _coconut_match_check_0 = True  #29 (line in Coconut source)
                if _coconut_match_check_0:  #29 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #29 (line in Coconut source)
                    if (defines)(xs, "__extract__"):  #29 (line in Coconut source)

                        return _coconut_tail_call_of(extract)(xs)  #29 (line in Coconut source)
                    else:  #29 (line in Coconut source)
                        _coconut_match_check_0 = False  #29 (line in Coconut source)

            if not _coconut_match_check_0:  #30 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #30 (line in Coconut source)
                if _coconut_match_args_len == 1:  #30 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #30 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, Compose if TYPE_CHECKING or _coconut_type(Compose) is _coconut_type else _coconut_checkable(Compose)):  #30 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Compose, 'Compose', 1)  # type: _coconut_matched_fields  #30 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #30 (line in Coconut source)
                            _coconut_match_set_name_xs = _coconut_match_temp_3[0]  #30 (line in Coconut source)
                            if not _coconut_match_kwargs:  #30 (line in Coconut source)
                                _coconut_match_check_0 = True  #30 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #30 (line in Coconut source)
                            _coconut_match_check_0 = None  #30 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_2, Compose, 'Compose', 1, ())  #30 (line in Coconut source)
                if _coconut_match_check_0:  #30 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #30 (line in Coconut source)

                    try:  #30 (line in Coconut source)
                        _coconut_tre_check_0 = copoint is _coconut_recursive_func_0  #30 (line in Coconut source)
                    except _coconut.NameError:  #30 (line in Coconut source)
                        _coconut_tre_check_0 = False  #30 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #30 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(copoint(xs))  #30 (line in Coconut source)
                        continue  #30 (line in Coconut source)
                    else:  #30 (line in Coconut source)
                        return _coconut_tail_call_of(copoint)(copoint(xs))  #30 (line in Coconut source)


            if not _coconut_match_check_0:  #31 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #31 (line in Coconut source)
                if _coconut_match_args_len == 1:  #31 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #31 (line in Coconut source)
                    if not _coconut_match_kwargs:  #31 (line in Coconut source)
                        _coconut_match_check_0 = True  #31 (line in Coconut source)
                if _coconut_match_check_0:  #31 (line in Coconut source)
                    _coconut_match_check_0 = False  #31 (line in Coconut source)
                    if not _coconut_match_check_0:  #31 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_4, InL if TYPE_CHECKING or _coconut_type(InL) is _coconut_type else _coconut_checkable(InL)):  #31 (line in Coconut source)
                            _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, InL, 'InL', 1)  # type: _coconut_matched_fields  #31 (line in Coconut source)
                            if _coconut_match_temp_5 is not None:  #31 (line in Coconut source)
                                _coconut_match_set_name_xs = _coconut_match_temp_5[0]  #31 (line in Coconut source)
                                _coconut_match_check_0 = True  #31 (line in Coconut source)
                        if _coconut_match_check_0:  #31 (line in Coconut source)
                            xs = _coconut_match_set_name_xs  #31 (line in Coconut source)

                    if not _coconut_match_check_0:  #31 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_temp_4  #31 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_6, InR if TYPE_CHECKING or _coconut_type(InR) is _coconut_type else _coconut_checkable(InR)):  #31 (line in Coconut source)
                            _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, InR, 'InR', 1)  # type: _coconut_matched_fields  #31 (line in Coconut source)
                            if _coconut_match_temp_7 is not None:  #31 (line in Coconut source)
                                _coconut_match_set_name_xs = _coconut_match_temp_7[0]  #31 (line in Coconut source)
                                _coconut_match_check_0 = True  #31 (line in Coconut source)
                        if _coconut_match_check_0:  #31 (line in Coconut source)
                            xs = _coconut_match_set_name_xs  #31 (line in Coconut source)

                    if not _coconut_match_check_0:  #31 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_temp_4  #31 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_8, Backwards if TYPE_CHECKING or _coconut_type(Backwards) is _coconut_type else _coconut_checkable(Backwards)):  #31 (line in Coconut source)
                            _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, Backwards, 'Backwards', 1)  # type: _coconut_matched_fields  #31 (line in Coconut source)
                            if _coconut_match_temp_9 is not None:  #31 (line in Coconut source)
                                _coconut_match_set_name_xs = _coconut_match_temp_9[0]  #31 (line in Coconut source)
                                _coconut_match_check_0 = True  #31 (line in Coconut source)
                        if _coconut_match_check_0:  #31 (line in Coconut source)
                            xs = _coconut_match_set_name_xs  #31 (line in Coconut source)

                    if not _coconut_match_check_0:  #31 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_match_temp_4  #31 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_10, Reverse if TYPE_CHECKING or _coconut_type(Reverse) is _coconut_type else _coconut_checkable(Reverse)):  #31 (line in Coconut source)
                            _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, Reverse, 'Reverse', 1)  # type: _coconut_matched_fields  #31 (line in Coconut source)
                            if _coconut_match_temp_11 is not None:  #31 (line in Coconut source)
                                _coconut_match_set_name_xs = _coconut_match_temp_11[0]  #31 (line in Coconut source)
                                _coconut_match_check_0 = True  #31 (line in Coconut source)
                        if _coconut_match_check_0:  #31 (line in Coconut source)
                            xs = _coconut_match_set_name_xs  #31 (line in Coconut source)

                if _coconut_match_check_0:  #31 (line in Coconut source)

                    try:  #31 (line in Coconut source)
                        _coconut_tre_check_0 = copoint is _coconut_recursive_func_0  #31 (line in Coconut source)
                    except _coconut.NameError:  #31 (line in Coconut source)
                        _coconut_tre_check_0 = False  #31 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #31 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(xs)  #31 (line in Coconut source)
                        continue  #31 (line in Coconut source)
                    else:  #31 (line in Coconut source)
                        return _coconut_tail_call_of(copoint)(xs)  #31 (line in Coconut source)


            if not _coconut_match_check_0:  #32 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #32 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #32 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #32 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_12, Newtype):  #32 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_12  #32 (line in Coconut source)
                        if not _coconut_match_kwargs:  #32 (line in Coconut source)
                            _coconut_match_check_0 = True  #32 (line in Coconut source)
                if _coconut_match_check_0:  #32 (line in Coconut source)
                    x = _coconut_match_set_name_x  #32 (line in Coconut source)

                    return _coconut_tail_call_of(x.unwrap)()  #32 (line in Coconut source)

            if not _coconut_match_check_0:  #33 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #33 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)):  #33 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #33 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_13  #33 (line in Coconut source)
                    if not _coconut_match_kwargs:  #33 (line in Coconut source)
                        _coconut_match_check_0 = True  #33 (line in Coconut source)
                if _coconut_match_check_0:  #33 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #33 (line in Coconut source)
                    if _is_plain_tuple(xs) and xs:  #33 (line in Coconut source)

                        return xs[-1]  #33 (line in Coconut source)
                    else:  #33 (line in Coconut source)
                        _coconut_match_check_0 = False  #33 (line in Coconut source)

            if not _coconut_match_check_0:  #34 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #34 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)):  #34 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #34 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_14  #34 (line in Coconut source)
                    if not _coconut_match_kwargs:  #34 (line in Coconut source)
                        _coconut_match_check_0 = True  #34 (line in Coconut source)
                if _coconut_match_check_0:  #34 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #34 (line in Coconut source)

                    return _coconut_tail_call_of(extract)(xs)  #34 (line in Coconut source)



            if not _coconut_match_check_0:  #22 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def copoint', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #22 (line in Coconut source)
            return None  #22 (line in Coconut source)

    _coconut_recursive_func_0 = copoint  #22 (line in Coconut source)



__all__ = ["copoint",]  #37 (line in Coconut source)
