#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xbfe08f13

# Compiled with Coconut version 3.4.0-post_dev138
# This file was compiled from ../../../../prelude-source/Data/Generics/Product/Typed.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Generics.Product.Typed (the generic-lens package): lenses by the types
of fields, for functions that don't care which record they're given:

    def verbose(settings: T.Any) -> bool = getTyped(LogLevel, settings) == Debug()
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev138', '39', True)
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



if TYPE_CHECKING:  #8 (line in Coconut source)
    import typing as T  #8 (line in Coconut source)
else:  #8 (line in Coconut source)
    try:  #8 (line in Coconut source)
        T = _coconut.typing  #8 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #8 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #8 (line in Coconut source)

from prelude.base.classes import _is_plain_tuple  #10 (line in Coconut source)
from prelude.Control.Lens.Lens import _replaced  # NOQA (private)  #11 (line in Coconut source)
from prelude.Control.Lens.Lens import lens  # NOQA (private)  #11 (line in Coconut source)
from prelude.Control.Lens.Plated import _is_a  #12 (line in Coconut source)
from prelude.Control.Lens.Type import Lens  #13 (line in Coconut source)
from prelude.Data.Generics.Internal import name_of_type  #14 (line in Coconut source)
from prelude.Data.Generics.Internal import only  #14 (line in Coconut source)
from prelude.Data.Generics.Product.Positions import setPosition  #15 (line in Coconut source)
from prelude.typevars import TypeForm  #16 (line in Coconut source)


@_coconut_tco  #19 (line in Coconut source)
def _index_of(tp: T.Any, parts: T.Any) -> int:  #19 (line in Coconut source)
    """Where the only part of a tuple is that has a type."""  #20 (line in Coconut source)
    return _coconut_tail_call_of(only)(  #21 (line in Coconut source)
        [i for i, part in enumerate(parts) if _is_a(tp, part)],  #22 (line in Coconut source)
        f"parts of a tuple have the type {tp}")  #23 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_index_of)  #19 (line in Coconut source)


if TYPE_CHECKING:  #27 (line in Coconut source)
    _coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #27 (line in Coconut source)
    @_coconut_tco  #27 (line in Coconut source)
    def getTyped(tp: TypeForm[_coconut_typevar_A_0], x: T.Any) -> _coconut_typevar_A_0:  #27 (line in Coconut source)
        """
    getTyped :: HasType a s => s -> a
    -- the value of the only field with a type, or the whole value if it has
    --  that type itself. It's an error if there isn't one, or several
    """  #27 (line in Coconut source)

        _coconut_case_x_0 = x  #34 (line in Coconut source)
        if _is_a(tp, _coconut_case_x_0):  #34 (line in Coconut source)
            return _coconut_case_x_0  #34 (line in Coconut source)
        _coconut_case_x_1 = x  #35 (line in Coconut source)
        if _is_plain_tuple(_coconut_case_x_1):  #35 (line in Coconut source)
            return _coconut_case_x_1[_index_of(tp, _coconut_case_x_1)]  #35 (line in Coconut source)
        _coconut_case_tp_0 = _coconut_case_x_2 = _coconut_sentinel  #36 (line in Coconut source)
        return getattr(_coconut_case_x_2, name_of_type(_coconut_case_tp_0, type(_coconut_case_x_2)))  #36 (line in Coconut source)


else:  #27 (line in Coconut source)
    @_coconut_tco  #27 (line in Coconut source)
    @_coconut_match_params('0 tp, x', {"x": 'T.Any'})  #27 (line in Coconut source)
    def getTyped(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #27 (line in Coconut source)
        """
    getTyped :: HasType a s => s -> a
    -- the value of the only field with a type, or the whole value if it has
    --  that type itself. It's an error if there isn't one, or several
    """  #27 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #27 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #27 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #27 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #27 (line in Coconut source)
        if not _coconut_match_check_0:  #34 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #34 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #34 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #34 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #34 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_0  #34 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_1  #34 (line in Coconut source)
                if not _coconut_match_kwargs:  #34 (line in Coconut source)
                    _coconut_match_check_0 = True  #34 (line in Coconut source)
            if _coconut_match_check_0:  #34 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #34 (line in Coconut source)
                x = _coconut_match_set_name_x  #34 (line in Coconut source)
                if _is_a(tp, x):  #34 (line in Coconut source)

                    return x  #34 (line in Coconut source)
                else:  #34 (line in Coconut source)
                    _coconut_match_check_0 = False  #34 (line in Coconut source)

        if not _coconut_match_check_0:  #35 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #35 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #35 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #35 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #35 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_2  #35 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_3  #35 (line in Coconut source)
                if not _coconut_match_kwargs:  #35 (line in Coconut source)
                    _coconut_match_check_0 = True  #35 (line in Coconut source)
            if _coconut_match_check_0:  #35 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #35 (line in Coconut source)
                x = _coconut_match_set_name_x  #35 (line in Coconut source)
                if _is_plain_tuple(x):  #35 (line in Coconut source)

                    return x[_index_of(tp, x)]  #35 (line in Coconut source)
                else:  #35 (line in Coconut source)
                    _coconut_match_check_0 = False  #35 (line in Coconut source)

        if not _coconut_match_check_0:  #36 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #36 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #36 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #36 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #36 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_4  #36 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_5  #36 (line in Coconut source)
                if not _coconut_match_kwargs:  #36 (line in Coconut source)
                    _coconut_match_check_0 = True  #36 (line in Coconut source)
            if _coconut_match_check_0:  #36 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #36 (line in Coconut source)
                x = _coconut_match_set_name_x  #36 (line in Coconut source)

                return _coconut_tail_call_of(getattr)(x, name_of_type(tp, type(x)))  #36 (line in Coconut source)



        if _coconut_match_check_0 is False:  #27 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def getTyped[A]', _coconut_match_args, _coconut_match_kwargs)  #27 (line in Coconut source)




if not TYPE_CHECKING:  #39 (line in Coconut source)
    _coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", infer_variance=True)  #39 (line in Coconut source)
if TYPE_CHECKING:  #39 (line in Coconut source)
    _coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", infer_variance=True)  #39 (line in Coconut source)
    @_coconut_tco  #39 (line in Coconut source)
    def setTyped(tp: T.Any, value: T.Any, x: _coconut_typevar_S_0) -> _coconut_typevar_S_0:  #39 (line in Coconut source)
        """
    setTyped :: HasType a s => a -> s -> s
    """  #39 (line in Coconut source)

        _coconut_case_tp_1 = tp  #44 (line in Coconut source)
        _coconut_case_value_0 = value  #44 (line in Coconut source)
        if _is_a(_coconut_case_tp_1, x):  #44 (line in Coconut source)
            return _coconut_case_value_0  #44 (line in Coconut source)
        _coconut_case_tp_2 = tp  #45 (line in Coconut source)
        _coconut_case_value_1 = value  #45 (line in Coconut source)
        if _is_plain_tuple(x):  #45 (line in Coconut source)
            return T.cast(  #45 (line in Coconut source)
                _coconut_typevar_S_0, setPosition(_index_of(_coconut_case_tp_2, x) + 1, _coconut_case_value_1, x))  #46 (line in Coconut source)
        _coconut_case_tp_3 = _coconut_case_x_3 = _coconut_sentinel  #48 (line in Coconut source)
        return _replaced(_coconut_case_x_3, **{name_of_type(_coconut_case_tp_3, type(_coconut_case_x_3)): value})  #48 (line in Coconut source)


else:  #39 (line in Coconut source)
    @_coconut_tco  #39 (line in Coconut source)
    @_coconut_match_params('0 tp, value, x', {"tp": 'T.Any', "value": 'T.Any'})  #39 (line in Coconut source)
    def setTyped(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #39 (line in Coconut source)
        """
    setTyped :: HasType a s => a -> s -> s
    """  #39 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #39 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #39 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #39 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #39 (line in Coconut source)
        if not _coconut_match_check_1:  #44 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #44 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("value" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #44 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #44 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("value")  #44 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #44 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_6  #44 (line in Coconut source)
                _coconut_match_set_name_value = _coconut_match_temp_7  #44 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_8  #44 (line in Coconut source)
                if not _coconut_match_kwargs:  #44 (line in Coconut source)
                    _coconut_match_check_1 = True  #44 (line in Coconut source)
            if _coconut_match_check_1:  #44 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #44 (line in Coconut source)
                value = _coconut_match_set_name_value  #44 (line in Coconut source)
                x = _coconut_match_set_name_x  #44 (line in Coconut source)
                if _is_a(tp, x):  #44 (line in Coconut source)

                    return value  #44 (line in Coconut source)
                else:  #44 (line in Coconut source)
                    _coconut_match_check_1 = False  #44 (line in Coconut source)

        if not _coconut_match_check_1:  #45 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #45 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("value" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #45 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #45 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("value")  #45 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #45 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_9  #45 (line in Coconut source)
                _coconut_match_set_name_value = _coconut_match_temp_10  #45 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_11  #45 (line in Coconut source)
                if not _coconut_match_kwargs:  #45 (line in Coconut source)
                    _coconut_match_check_1 = True  #45 (line in Coconut source)
            if _coconut_match_check_1:  #45 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #45 (line in Coconut source)
                value = _coconut_match_set_name_value  #45 (line in Coconut source)
                x = _coconut_match_set_name_x  #45 (line in Coconut source)
                if _is_plain_tuple(x):  #45 (line in Coconut source)

                    return T.cast(  #45 (line in Coconut source)
                        _coconut_typevar_S_0, setPosition(_index_of(tp, x) + 1, value, x))  #46 (line in Coconut source)
                else:  #45 (line in Coconut source)
                    _coconut_match_check_1 = False  #45 (line in Coconut source)

        if not _coconut_match_check_1:  #48 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #48 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("value" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #48 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #48 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("value")  #48 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #48 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_12  #48 (line in Coconut source)
                _coconut_match_set_name_value = _coconut_match_temp_13  #48 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_14  #48 (line in Coconut source)
                if not _coconut_match_kwargs:  #48 (line in Coconut source)
                    _coconut_match_check_1 = True  #48 (line in Coconut source)
            if _coconut_match_check_1:  #48 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #48 (line in Coconut source)
                value = _coconut_match_set_name_value  #48 (line in Coconut source)
                x = _coconut_match_set_name_x  #48 (line in Coconut source)

                return _coconut_tail_call_of(_replaced)(x, **{name_of_type(tp, type(x)): value})  #48 (line in Coconut source)



        if _coconut_match_check_1 is False:  #39 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def setTyped[S]', _coconut_match_args, _coconut_match_kwargs)  #39 (line in Coconut source)




@_coconut_tco  #51 (line in Coconut source)
def typed(tp: T.Any) -> Lens:  #51 (line in Coconut source)
    """
    typed :: HasType a s => Lens s s a a
    """  #54 (line in Coconut source)
    return _coconut_tail_call_of(lens)(_coconut_partial(getTyped, tp), lambda x, value: setTyped(tp, value, x))  #55 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(typed)  #51 (line in Coconut source)


__all__ = ["typed", "getTyped", "setTyped"]  #58 (line in Coconut source)
