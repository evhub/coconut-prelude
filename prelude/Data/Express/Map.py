#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xcc555f58

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Data/Express/Map.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Express.Map: changing what's in an expression.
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

from prelude.Data.Express.Core import App  #7 (line in Coconut source)
from prelude.Data.Express.Core import Expr  #7 (line in Coconut source)
from prelude.Data.Express.Core import Value  #7 (line in Coconut source)
from prelude.Data.Express.Core import isConst  #7 (line in Coconut source)


if TYPE_CHECKING:  #10 (line in Coconut source)
    @_coconut_tco  #10 (line in Coconut source)
    def mapValues(func: _coconut.typing.Callable[[Value], Expr], e: Expr) -> Expr:  #10 (line in Coconut source)
        """
    mapValues :: (Expr -> Expr) -> Expr -> Expr
    -- changes the constants and variables
    """  #10 (line in Coconut source)

        if _coconut.isinstance(e, App):  #16 (line in Coconut source)
            f = _coconut.data_fields_tuple(_coconut.fields_of(App)(e))[0]  #16 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(App)(e))[1]  #16 (line in Coconut source)
            _coconut_case_e_0 = e  #16 (line in Coconut source)
            _coconut_where_f__0 = mapValues(func, f)  #17 (line in Coconut source)
            _coconut_where_x__0 = mapValues(func, x)  #18 (line in Coconut source)
            return _coconut_case_e_0 if _coconut_where_f__0 is f and _coconut_where_x__0 is x else App(_coconut_where_f__0, _coconut_where_x__0)  #16 (line in Coconut source)

        return func(T.cast(Value, e))  #19 (line in Coconut source)


else:  #10 (line in Coconut source)
    @_coconut_tco  #10 (line in Coconut source)
    @_coconut_match_params('0 func, e', {"func": '_coconut.typing.Callable[[Value], Expr]', "e": 'Expr', "return": 'Expr'})  #10 (line in Coconut source)
    def mapValues(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #10 (line in Coconut source)
        """
    mapValues :: (Expr -> Expr) -> Expr -> Expr
    -- changes the constants and variables
    """  #10 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #10 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #10 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #10 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #10 (line in Coconut source)
        if not _coconut_match_check_0:  #16 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #16 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("e" in _coconut_match_kwargs)):  #16 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #16 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("e")  #16 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_1, App if TYPE_CHECKING or _coconut_type(App) is _coconut_type else _coconut_checkable(App)):  #16 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_0  #16 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_match_temp_1  #16 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_1, App, 'App', 2, data=False)  #16 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #16 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_2[0]  #16 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_2[1]  #16 (line in Coconut source)
                        if not _coconut_match_kwargs:  #16 (line in Coconut source)
                            _coconut_match_check_0 = True  #16 (line in Coconut source)
            if _coconut_match_check_0:  #16 (line in Coconut source)
                func = _coconut_match_set_name_func  #16 (line in Coconut source)
                e = _coconut_match_set_name_e  #16 (line in Coconut source)
                f = _coconut_match_set_name_f  #16 (line in Coconut source)
                x = _coconut_match_set_name_x  #16 (line in Coconut source)

                _coconut_where_f__0 = mapValues(func, f)  #17 (line in Coconut source)
                _coconut_where_x__0 = mapValues(func, x)  #18 (line in Coconut source)
                if _coconut_where_f__0 is f and _coconut_where_x__0 is x:  #16 (line in Coconut source)
                    return e  #16 (line in Coconut source)
                return _coconut_tail_call_of(App)(_coconut_where_f__0, _coconut_where_x__0)  #16 (line in Coconut source)


        if not _coconut_match_check_0:  #19 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #19 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("e" in _coconut_match_kwargs)):  #19 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #19 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("e")  #19 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_3  #19 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_match_temp_4  #19 (line in Coconut source)
                if not _coconut_match_kwargs:  #19 (line in Coconut source)
                    _coconut_match_check_0 = True  #19 (line in Coconut source)
            if _coconut_match_check_0:  #19 (line in Coconut source)
                func = _coconut_match_set_name_func  #19 (line in Coconut source)
                e = _coconut_match_set_name_e  #19 (line in Coconut source)

                return _coconut_tail_call_of(func)(T.cast(Value, e))  #19 (line in Coconut source)



        if _coconut_match_check_0 is False:  #10 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def mapValues', _coconut_match_args, _coconut_match_kwargs)  #10 (line in Coconut source)




@_coconut_tco  #22 (line in Coconut source)
def mapVars(func: _coconut.typing.Callable[[Value], Expr], e: Expr) -> Expr:  #22 (line in Coconut source)
    """
    mapVars :: (Expr -> Expr) -> Expr -> Expr
    """  #25 (line in Coconut source)
    return _coconut_tail_call_of(mapValues)(lambda v: func(v) if v.isVar else v, e)  #26 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapVars)  #22 (line in Coconut source)


@_coconut_tco  #29 (line in Coconut source)
def mapConsts(func: _coconut.typing.Callable[[Value], Expr], e: Expr) -> Expr:  #29 (line in Coconut source)
    """
    mapConsts :: (Expr -> Expr) -> Expr -> Expr
    """  #32 (line in Coconut source)
    return _coconut_tail_call_of(mapValues)(lambda v: func(v) if isConst(v) else v, e)  #33 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapConsts)  #29 (line in Coconut source)


@_coconut_tco  #36 (line in Coconut source)
def mapSubexprs(func: _coconut.typing.Callable[[Expr], _coconut.typing.Optional[Expr]], e: Expr) -> Expr:  #36 (line in Coconut source)
    """
    mapSubexprs :: (Expr -> Maybe Expr) -> Expr -> Expr
    -- replaces what func gives something for, from the outside in
    """  #40 (line in Coconut source)
    if (found := func(e)) is not None:  #42 (line in Coconut source)
        return found  #42 (line in Coconut source)
    if (isinstance)(e, App):  #45 (line in Coconut source)
        return _coconut_tail_call_of(App)(  #43 (line in Coconut source)
                mapSubexprs(func, e.func), mapSubexprs(func, e.arg))  #44 (line in Coconut source)
    return e  #45 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapSubexprs)  #36 (line in Coconut source)


if TYPE_CHECKING:  #50 (line in Coconut source)
    @_coconut_tco  #50 (line in Coconut source)
    def substituteValues(e: Expr, bindings: T.Mapping[Expr, Expr]) -> Expr:  #50 (line in Coconut source)
        """
    (//-) :: Expr -> [(Expr,Expr)] -> Expr
    -- replaces constants and variables
    """  #50 (line in Coconut source)

        if not bindings:  #56 (line in Coconut source)
            return e  #56 (line in Coconut source)
        if _coconut.isinstance(e, App):  #58 (line in Coconut source)
            func = _coconut.data_fields_tuple(_coconut.fields_of(App)(e))[0]  #58 (line in Coconut source)
            arg = _coconut.data_fields_tuple(_coconut.fields_of(App)(e))[1]  #58 (line in Coconut source)
            _coconut_case_e_1 = e  #58 (line in Coconut source)
            _coconut_where_new_func_0 = substituteValues(func, bindings)  #61 (line in Coconut source)
            _coconut_where_new_arg_0 = substituteValues(arg, bindings)  #62 (line in Coconut source)
            return (_coconut_case_e_1 if _coconut_where_new_func_0 is func and _coconut_where_new_arg_0 is arg  #58 (line in Coconut source)
                else App(_coconut_where_new_func_0, _coconut_where_new_arg_0))  #59 (line in Coconut source)

        return bindings.get(e, e)  #63 (line in Coconut source)


else:  #50 (line in Coconut source)
    @_coconut_tco  #50 (line in Coconut source)
    @_coconut_match_params('0 e, bindings', {"e": 'Expr', "bindings": 'T.Mapping[Expr, Expr]', "return": 'Expr'})  #50 (line in Coconut source)
    def substituteValues(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #50 (line in Coconut source)
        """
    (//-) :: Expr -> [(Expr,Expr)] -> Expr
    -- replaces constants and variables
    """  #50 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #50 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #50 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #50 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #50 (line in Coconut source)
        if not _coconut_match_check_1:  #56 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #56 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("e" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("bindings" in _coconut_match_kwargs)):  #56 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("e")  #56 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("bindings")  #56 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_match_temp_5  #56 (line in Coconut source)
                _coconut_match_set_name_bindings = _coconut_match_temp_6  #56 (line in Coconut source)
                if not _coconut_match_kwargs:  #56 (line in Coconut source)
                    _coconut_match_check_1 = True  #56 (line in Coconut source)
            if _coconut_match_check_1:  #56 (line in Coconut source)
                e = _coconut_match_set_name_e  #56 (line in Coconut source)
                bindings = _coconut_match_set_name_bindings  #56 (line in Coconut source)
                if not bindings:  #56 (line in Coconut source)

                    return e  #56 (line in Coconut source)
                else:  #56 (line in Coconut source)
                    _coconut_match_check_1 = False  #56 (line in Coconut source)

        if not _coconut_match_check_1:  #57 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #57 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("e" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("bindings" in _coconut_match_kwargs)):  #57 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("e")  #57 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("bindings")  #57 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_7, App if TYPE_CHECKING or _coconut_type(App) is _coconut_type else _coconut_checkable(App)):  #57 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_match_temp_7  #57 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_7, App, 'App', 2, data=False)  #57 (line in Coconut source)
                    _coconut_match_set_name_bindings = _coconut_match_temp_8  #57 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #57 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_9[0]  #57 (line in Coconut source)
                        _coconut_match_set_name_arg = _coconut_match_temp_9[1]  #57 (line in Coconut source)
                        if not _coconut_match_kwargs:  #57 (line in Coconut source)
                            _coconut_match_check_1 = True  #57 (line in Coconut source)
            if _coconut_match_check_1:  #57 (line in Coconut source)
                e = _coconut_match_set_name_e  #57 (line in Coconut source)
                func = _coconut_match_set_name_func  #57 (line in Coconut source)
                arg = _coconut_match_set_name_arg  #57 (line in Coconut source)
                bindings = _coconut_match_set_name_bindings  #57 (line in Coconut source)

                _coconut_where_new_func_0 = substituteValues(func, bindings)  #61 (line in Coconut source)
                _coconut_where_new_arg_0 = substituteValues(arg, bindings)  #62 (line in Coconut source)
                if _coconut_where_new_func_0 is func and _coconut_where_new_arg_0 is arg:  #58 (line in Coconut source)
                    return e  #58 (line in Coconut source)
                return _coconut_tail_call_of(App)(_coconut_where_new_func_0, _coconut_where_new_arg_0)  #58 (line in Coconut source)


        if not _coconut_match_check_1:  #63 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #63 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("e" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("bindings" in _coconut_match_kwargs)):  #63 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("e")  #63 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("bindings")  #63 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_match_temp_10  #63 (line in Coconut source)
                _coconut_match_set_name_bindings = _coconut_match_temp_11  #63 (line in Coconut source)
                if not _coconut_match_kwargs:  #63 (line in Coconut source)
                    _coconut_match_check_1 = True  #63 (line in Coconut source)
            if _coconut_match_check_1:  #63 (line in Coconut source)
                e = _coconut_match_set_name_e  #63 (line in Coconut source)
                bindings = _coconut_match_set_name_bindings  #63 (line in Coconut source)

                return _coconut_tail_call_of(bindings.get)(e, e)  #63 (line in Coconut source)



        if _coconut_match_check_1 is False:  #50 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def substituteValues', _coconut_match_args, _coconut_match_kwargs)  #50 (line in Coconut source)




@_coconut_tco  #66 (line in Coconut source)
def substituteSubexprs(e: Expr, bindings: T.Mapping[Expr, Expr]) -> Expr:  #66 (line in Coconut source)
    """
    (//) :: Expr -> [(Expr,Expr)] -> Expr
    -- replaces expressions anywhere in another
    """  #70 (line in Coconut source)
    return _coconut_tail_call_of(mapSubexprs)(bindings.get, e)  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(substituteSubexprs)  #66 (line in Coconut source)


@_coconut_tco  #74 (line in Coconut source)
def renameVarsBy(func: _coconut.typing.Callable[[str], str], e: Expr) -> Expr:  #74 (line in Coconut source)
    """
    renameVarsBy :: (String -> String) -> Expr -> Expr
    """  #77 (line in Coconut source)
    return _coconut_tail_call_of(mapVars)(lambda v: Value("_" + func(v.name[1:]), v.tp, v.value), e)  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renameVarsBy)  #74 (line in Coconut source)


__all__ = [  #81 (line in Coconut source)
    "mapConsts",  #82 (line in Coconut source)
    "mapSubexprs",  #83 (line in Coconut source)
    "mapValues",  #84 (line in Coconut source)
    "mapVars",  #85 (line in Coconut source)
    "renameVarsBy",  #86 (line in Coconut source)
    "substituteSubexprs",  #87 (line in Coconut source)
    "substituteValues"]  #88 (line in Coconut source)
