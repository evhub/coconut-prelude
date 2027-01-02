#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xac5daafb

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Data/Profunctor/Sieve.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Profunctor.Sieve (the profunctors package): profunctors that hold a
function to a Functor of their output (Sieve), or from one of their input
(Cosieve).
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

from prelude.base.instances import defines  #9 (line in Coconut source)
from prelude.base.instances import method  #9 (line in Coconut source)
from prelude.base.instances import noInstance  #9 (line in Coconut source)
from prelude.Control.Arrow import Kleisli  #10 (line in Coconut source)
from prelude.Control.Comonad import Cokleisli  #11 (line in Coconut source)
from prelude.Data.Functor.Const import Const  #12 (line in Coconut source)
from prelude.Data.Functor.Identity import Identity  #13 (line in Coconut source)
from prelude.Data.Profunctor import Costar  #14 (line in Coconut source)
from prelude.Data.Profunctor import Forget  #14 (line in Coconut source)
from prelude.Data.Profunctor import Star  #14 (line in Coconut source)
from prelude.Data.Tagged import Tagged  #15 (line in Coconut source)


if TYPE_CHECKING:  #18 (line in Coconut source)
    @_coconut_tco  #18 (line in Coconut source)
    def sieve(p: T.Any, x: T.Any) -> T.Any:  #18 (line in Coconut source)
        """
    sieve :: Sieve p f => p a b -> a -> f b
    -- for a type of your own, the __sieve__(self, x) method
    """  #18 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Star, 'Star', 1)  # type: _coconut_matched_fields  #25 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Kleisli, 'Kleisli', 1)  # type: _coconut_matched_fields  #26 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Forget, 'Forget', 1)  # type: _coconut_matched_fields  #27 (line in Coconut source)
        _coconut_case_p_0 = p  #24 (line in Coconut source)
        _coconut_case_x_0 = x  #24 (line in Coconut source)
        if (defines)(_coconut_case_p_0, "__sieve__"):  #24 (line in Coconut source)
            return method(_coconut_case_p_0, "__sieve__")(_coconut_case_x_0)  #24 (line in Coconut source)
        if _coconut.isinstance(p, Star):  #25 (line in Coconut source)
            _coconut_case_f_0 = _coconut_sentinel  #25 (line in Coconut source)
            return _coconut_case_f_0(x)  #25 (line in Coconut source)
        if _coconut.isinstance(p, Kleisli):  #26 (line in Coconut source)
            _coconut_case_f_1 = _coconut_sentinel  #26 (line in Coconut source)
            return _coconut_case_f_1(x)  #26 (line in Coconut source)
        if _coconut.isinstance(p, Forget):  #27 (line in Coconut source)
            _coconut_case_f_2 = _coconut_sentinel  #27 (line in Coconut source)
            return Const(_coconut_case_f_2(x))  #27 (line in Coconut source)
        _coconut_case_p_1 = _coconut_sentinel  #28 (line in Coconut source)
        _coconut_case_x_1 = x  #28 (line in Coconut source)
        if callable(_coconut_case_p_1) and not (defines)(_coconut_case_p_1, "__dimap__"):  #28 (line in Coconut source)
            return Identity(_coconut_case_p_1(_coconut_case_x_1))  #28 (line in Coconut source)
        _coconut_case_p_2 = _coconut_sentinel  #29 (line in Coconut source)
        return noInstance("Sieve", _coconut_case_p_2)  #29 (line in Coconut source)


else:  #18 (line in Coconut source)
    @_coconut_tco  #18 (line in Coconut source)
    @_coconut_match_params('0 p, x', {"p": 'T.Any', "x": 'T.Any', "return": 'T.Any'})  #18 (line in Coconut source)
    def sieve(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #18 (line in Coconut source)
        """
    sieve :: Sieve p f => p a b -> a -> f b
    -- for a type of your own, the __sieve__(self, x) method
    """  #18 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #18 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #18 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #18 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #18 (line in Coconut source)
        if not _coconut_match_check_0:  #24 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #24 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #24 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #24 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #24 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_0  #24 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_1  #24 (line in Coconut source)
                if not _coconut_match_kwargs:  #24 (line in Coconut source)
                    _coconut_match_check_0 = True  #24 (line in Coconut source)
            if _coconut_match_check_0:  #24 (line in Coconut source)
                p = _coconut_match_set_name_p  #24 (line in Coconut source)
                x = _coconut_match_set_name_x  #24 (line in Coconut source)
                if (defines)(p, "__sieve__"):  #24 (line in Coconut source)

                    return _coconut_tail_call_of(method(p, "__sieve__"))(x)  #24 (line in Coconut source)
                else:  #24 (line in Coconut source)
                    _coconut_match_check_0 = False  #24 (line in Coconut source)

        if not _coconut_match_check_0:  #25 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #25 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #25 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #25 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #25 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Star if TYPE_CHECKING or _coconut_type(Star) is _coconut_type else _coconut_checkable(Star)):  #25 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_2, Star, 'Star', 1)  # type: _coconut_matched_fields  #25 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_3  #25 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #25 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_4[0]  #25 (line in Coconut source)
                        if not _coconut_match_kwargs:  #25 (line in Coconut source)
                            _coconut_match_check_0 = True  #25 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_4 is None:  #25 (line in Coconut source)
                        _coconut_match_check_0 = None  #25 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, Star, 'Star', 1, ())  #25 (line in Coconut source)
            if _coconut_match_check_0:  #25 (line in Coconut source)
                f = _coconut_match_set_name_f  #25 (line in Coconut source)
                x = _coconut_match_set_name_x  #25 (line in Coconut source)

                return _coconut_tail_call_of(f)(x)  #25 (line in Coconut source)

        if not _coconut_match_check_0:  #26 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #26 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #26 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #26 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #26 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, Kleisli if TYPE_CHECKING or _coconut_type(Kleisli) is _coconut_type else _coconut_checkable(Kleisli)):  #26 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_5, Kleisli, 'Kleisli', 1)  # type: _coconut_matched_fields  #26 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_6  #26 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #26 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_7[0]  #26 (line in Coconut source)
                        if not _coconut_match_kwargs:  #26 (line in Coconut source)
                            _coconut_match_check_0 = True  #26 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #26 (line in Coconut source)
                        _coconut_match_check_0 = None  #26 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_5, Kleisli, 'Kleisli', 1, ())  #26 (line in Coconut source)
            if _coconut_match_check_0:  #26 (line in Coconut source)
                f = _coconut_match_set_name_f  #26 (line in Coconut source)
                x = _coconut_match_set_name_x  #26 (line in Coconut source)

                return _coconut_tail_call_of(f)(x)  #26 (line in Coconut source)

        if not _coconut_match_check_0:  #27 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #27 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #27 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #27 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #27 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, Forget if TYPE_CHECKING or _coconut_type(Forget) is _coconut_type else _coconut_checkable(Forget)):  #27 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_8, Forget, 'Forget', 1)  # type: _coconut_matched_fields  #27 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_9  #27 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #27 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_10[0]  #27 (line in Coconut source)
                        if not _coconut_match_kwargs:  #27 (line in Coconut source)
                            _coconut_match_check_0 = True  #27 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_10 is None:  #27 (line in Coconut source)
                        _coconut_match_check_0 = None  #27 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_8, Forget, 'Forget', 1, ())  #27 (line in Coconut source)
            if _coconut_match_check_0:  #27 (line in Coconut source)
                f = _coconut_match_set_name_f  #27 (line in Coconut source)
                x = _coconut_match_set_name_x  #27 (line in Coconut source)

                return _coconut_tail_call_of(Const)(f(x))  #27 (line in Coconut source)

        if not _coconut_match_check_0:  #28 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #28 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #28 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #28 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #28 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_11  #28 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_12  #28 (line in Coconut source)
                if not _coconut_match_kwargs:  #28 (line in Coconut source)
                    _coconut_match_check_0 = True  #28 (line in Coconut source)
            if _coconut_match_check_0:  #28 (line in Coconut source)
                p = _coconut_match_set_name_p  #28 (line in Coconut source)
                x = _coconut_match_set_name_x  #28 (line in Coconut source)
                if callable(p) and not (defines)(p, "__dimap__"):  #28 (line in Coconut source)

                    return _coconut_tail_call_of(Identity)(p(x))  #28 (line in Coconut source)
                else:  #28 (line in Coconut source)
                    _coconut_match_check_0 = False  #28 (line in Coconut source)

        if not _coconut_match_check_0:  #29 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #29 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("p" not in _coconut_match_kwargs):  #29 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_args[0]  #29 (line in Coconut source)
                if not _coconut_match_kwargs:  #29 (line in Coconut source)
                    _coconut_match_check_0 = True  #29 (line in Coconut source)
            if _coconut_match_check_0:  #29 (line in Coconut source)
                p = _coconut_match_set_name_p  #29 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Sieve", p)  #29 (line in Coconut source)



        if not _coconut_match_check_0:  #18 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def sieve', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #18 (line in Coconut source)




if TYPE_CHECKING:  #32 (line in Coconut source)
    @_coconut_tco  #32 (line in Coconut source)
    def cosieve(p: T.Any, xs: T.Any) -> T.Any:  #32 (line in Coconut source)
        """
    cosieve :: Cosieve p f => p a b -> f a -> b
    -- for a type of your own, the __cosieve__(self, xs) method
    """  #32 (line in Coconut source)

        _coconut_case_fields_3 = _coconut_match_fields(None, Costar, 'Costar', 1)  # type: _coconut_matched_fields  #39 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Cokleisli, 'Cokleisli', 1)  # type: _coconut_matched_fields  #40 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Tagged, 'Tagged', 1)  # type: _coconut_matched_fields  #41 (line in Coconut source)
        _coconut_case_p_3 = p  #38 (line in Coconut source)
        _coconut_case_xs_0 = xs  #38 (line in Coconut source)
        if (defines)(_coconut_case_p_3, "__cosieve__"):  #38 (line in Coconut source)
            return method(_coconut_case_p_3, "__cosieve__")(_coconut_case_xs_0)  #38 (line in Coconut source)
        if _coconut.isinstance(p, Costar):  #39 (line in Coconut source)
            _coconut_case_f_3 = _coconut_sentinel  #39 (line in Coconut source)
            return _coconut_case_f_3(xs)  #39 (line in Coconut source)
        if _coconut.isinstance(p, Cokleisli):  #40 (line in Coconut source)
            _coconut_case_f_4 = _coconut_sentinel  #40 (line in Coconut source)
            return _coconut_case_f_4(xs)  #40 (line in Coconut source)
        if _coconut.isinstance(p, Tagged):  #41 (line in Coconut source)
            y = _coconut_sentinel  #41 (line in Coconut source)
            return y  #41 (line in Coconut source)
        _coconut_case_p_4 = _coconut_sentinel  #42 (line in Coconut source)
        _coconut_case_xs_1 = xs  #42 (line in Coconut source)
        if callable(_coconut_case_p_4) and not (defines)(_coconut_case_p_4, "__dimap__"):  #42 (line in Coconut source)
            return _coconut_case_p_4(_coconut_case_xs_1.runIdentity)  #42 (line in Coconut source)
        _coconut_case_p_5 = _coconut_sentinel  #43 (line in Coconut source)
        return noInstance("Cosieve", _coconut_case_p_5)  #43 (line in Coconut source)


else:  #32 (line in Coconut source)
    @_coconut_tco  #32 (line in Coconut source)
    @_coconut_match_params('0 p, xs', {"p": 'T.Any', "xs": 'T.Any', "return": 'T.Any'})  #32 (line in Coconut source)
    def cosieve(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #32 (line in Coconut source)
        """
    cosieve :: Cosieve p f => p a b -> f a -> b
    -- for a type of your own, the __cosieve__(self, xs) method
    """  #32 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #32 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #32 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #32 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #32 (line in Coconut source)
        if not _coconut_match_check_1:  #38 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #38 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #38 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #38 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #38 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_13  #38 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_14  #38 (line in Coconut source)
                if not _coconut_match_kwargs:  #38 (line in Coconut source)
                    _coconut_match_check_1 = True  #38 (line in Coconut source)
            if _coconut_match_check_1:  #38 (line in Coconut source)
                p = _coconut_match_set_name_p  #38 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #38 (line in Coconut source)
                if (defines)(p, "__cosieve__"):  #38 (line in Coconut source)

                    return _coconut_tail_call_of(method(p, "__cosieve__"))(xs)  #38 (line in Coconut source)
                else:  #38 (line in Coconut source)
                    _coconut_match_check_1 = False  #38 (line in Coconut source)

        if not _coconut_match_check_1:  #39 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #39 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #39 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0]  #39 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #39 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, Costar if TYPE_CHECKING or _coconut_type(Costar) is _coconut_type else _coconut_checkable(Costar)):  #39 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_15, Costar, 'Costar', 1)  # type: _coconut_matched_fields  #39 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_16  #39 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #39 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_17[0]  #39 (line in Coconut source)
                        if not _coconut_match_kwargs:  #39 (line in Coconut source)
                            _coconut_match_check_1 = True  #39 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_17 is None:  #39 (line in Coconut source)
                        _coconut_match_check_1 = None  #39 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_15, Costar, 'Costar', 1, ())  #39 (line in Coconut source)
            if _coconut_match_check_1:  #39 (line in Coconut source)
                f = _coconut_match_set_name_f  #39 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #39 (line in Coconut source)

                return _coconut_tail_call_of(f)(xs)  #39 (line in Coconut source)

        if not _coconut_match_check_1:  #40 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #40 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #40 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0]  #40 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #40 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, Cokleisli if TYPE_CHECKING or _coconut_type(Cokleisli) is _coconut_type else _coconut_checkable(Cokleisli)):  #40 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_18, Cokleisli, 'Cokleisli', 1)  # type: _coconut_matched_fields  #40 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_19  #40 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #40 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_20[0]  #40 (line in Coconut source)
                        if not _coconut_match_kwargs:  #40 (line in Coconut source)
                            _coconut_match_check_1 = True  #40 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_20 is None:  #40 (line in Coconut source)
                        _coconut_match_check_1 = None  #40 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_18, Cokleisli, 'Cokleisli', 1, ())  #40 (line in Coconut source)
            if _coconut_match_check_1:  #40 (line in Coconut source)
                f = _coconut_match_set_name_f  #40 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #40 (line in Coconut source)

                return _coconut_tail_call_of(f)(xs)  #40 (line in Coconut source)

        if not _coconut_match_check_1:  #41 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #41 (line in Coconut source)
            if _coconut_match_args_len == 2:  #41 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0]  #41 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_21, Tagged if TYPE_CHECKING or _coconut_type(Tagged) is _coconut_type else _coconut_checkable(Tagged)):  #41 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_fields(_coconut_match_temp_21, Tagged, 'Tagged', 1)  # type: _coconut_matched_fields  #41 (line in Coconut source)
                    if _coconut_match_temp_22 is not None:  #41 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_22[0]  #41 (line in Coconut source)
                        if not _coconut_match_kwargs:  #41 (line in Coconut source)
                            _coconut_match_check_1 = True  #41 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_22 is None:  #41 (line in Coconut source)
                        _coconut_match_check_1 = None  #41 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_21, Tagged, 'Tagged', 1, ())  #41 (line in Coconut source)
            if _coconut_match_check_1:  #41 (line in Coconut source)
                y = _coconut_match_set_name_y  #41 (line in Coconut source)

                return y  #41 (line in Coconut source)

        if not _coconut_match_check_1:  #42 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #42 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("p" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #42 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("p")  #42 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #42 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_temp_23  #42 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_24  #42 (line in Coconut source)
                if not _coconut_match_kwargs:  #42 (line in Coconut source)
                    _coconut_match_check_1 = True  #42 (line in Coconut source)
            if _coconut_match_check_1:  #42 (line in Coconut source)
                p = _coconut_match_set_name_p  #42 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #42 (line in Coconut source)
                if callable(p) and not (defines)(p, "__dimap__"):  #42 (line in Coconut source)

                    return _coconut_tail_call_of(p)(xs.runIdentity)  #42 (line in Coconut source)
                else:  #42 (line in Coconut source)
                    _coconut_match_check_1 = False  #42 (line in Coconut source)

        if not _coconut_match_check_1:  #43 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #43 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("p" not in _coconut_match_kwargs):  #43 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_args[0]  #43 (line in Coconut source)
                if not _coconut_match_kwargs:  #43 (line in Coconut source)
                    _coconut_match_check_1 = True  #43 (line in Coconut source)
            if _coconut_match_check_1:  #43 (line in Coconut source)
                p = _coconut_match_set_name_p  #43 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("Cosieve", p)  #43 (line in Coconut source)



        if not _coconut_match_check_1:  #32 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def cosieve', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #32 (line in Coconut source)




__all__ = ["sieve", "cosieve"]  #46 (line in Coconut source)
