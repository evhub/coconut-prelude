#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc839011e

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/base/ok.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
The result of converting something from a database, which keeps every reason
that it failed.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.classes import Monadic  #8 (line in Coconut source)
from prelude.base.classes import asTypeOf  #8 (line in Coconut source)
from prelude.base.types import ErrorCall  #9 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #12 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #22 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #33 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #38 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #43 (line in Coconut source)
if TYPE_CHECKING: _coconut_union_type_Result: 'Result[_coconut.typing.Any]'  #12 (line in Coconut source)
class _coconut_union_Result(_coconut.union_base, Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #12 (line in Coconut source)
    """
    data Ok a = Errors [SomeException] | Ok a
    -- a Monad and an Alternative; two Errors are always equal
    """  #16 (line in Coconut source)
    __slots__ = ()  #12 (line in Coconut source)
    if TYPE_CHECKING:  #12 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Result[_coconut.typing.Any]], ...]]'  #12 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Result[_coconut.typing.Any]]]'  #12 (line in Coconut source)
    else:  #12 (line in Coconut source)
        _coconut_union_variants = ('Errors', 'Ok')  #12 (line in Coconut source)

    @staticmethod  #21 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_0) -> Result[_coconut_typevar_B_0]:  #22 (line in Coconut source)
        return Ok(x)  #22 (line in Coconut source)


    @staticmethod  #24 (line in Coconut source)
    def __fail__(msg: str) -> Result[T.Any]:  #25 (line in Coconut source)
        return Errors([ErrorCall(msg),])  #25 (line in Coconut source)


    @staticmethod  #27 (line in Coconut source)
    def __throwM__(exc: Exception) -> Result[T.Any]:  #28 (line in Coconut source)
        return Errors([exc,])  #28 (line in Coconut source)


    @staticmethod  #30 (line in Coconut source)
    def __empty__() -> Result[T.Any]:  #31 (line in Coconut source)
        return Errors([])  #31 (line in Coconut source)


    if TYPE_CHECKING:  #33 (line in Coconut source)
        def __fmap__(self: _coconut.typing.Union[Errors[_coconut_typevar_A_0], Ok[_coconut_typevar_A_0]], func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_1]) -> Result[_coconut_typevar_B_1]:  # pyright: ignore[reportGeneralTypeIssues]  #33 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #33 (line in Coconut source)
                if _coconut.isinstance(self, Ok) or _coconut.isinstance(self, Errors):  #33 (line in Coconut source)
                    pass  #33 (line in Coconut source)
                else:  #33 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #33 (line in Coconut source)
            if _coconut.isinstance(self, Ok):  #35 (line in Coconut source)
                x = self.x  #35 (line in Coconut source)
                return Ok(func(x))  #35 (line in Coconut source)
            if _coconut.isinstance(self, Errors):  #36 (line in Coconut source)
                errors = self.errors  #36 (line in Coconut source)
                return Errors(errors)  #36 (line in Coconut source)

            raise _coconut.NotImplementedError  #33 (line in Coconut source)
    else:  #33 (line in Coconut source)
        @_coconut_match_params('1 self, func')  #33 (line in Coconut source)
        def __fmap__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #33 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #33 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #33 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #33 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #33 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #33 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #33 (line in Coconut source)
            if not _coconut_match_check_0:  #35 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #35 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #35 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #35 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #35 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, Ok):  #35 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_data_fields(_coconut_match_temp_0, Ok, 'Ok', 1)  #35 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_1  #35 (line in Coconut source)
                        if _coconut_match_temp_2 is not None:  #35 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_2[0]  #35 (line in Coconut source)
                            if not _coconut_match_kwargs:  #35 (line in Coconut source)
                                _coconut_match_check_0 = True  #35 (line in Coconut source)
                if _coconut_match_check_0:  #35 (line in Coconut source)
                    x = _coconut_match_set_name_x  #35 (line in Coconut source)
                    func = _coconut_match_set_name_func  #35 (line in Coconut source)

                    return Ok(func(x))  #35 (line in Coconut source)

            if not _coconut_match_check_0:  #36 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #36 (line in Coconut source)
                if _coconut_match_args_len == 2:  #36 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0]  #36 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_3, Errors):  #36 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_data_fields(_coconut_match_temp_3, Errors, 'Errors', 1)  #36 (line in Coconut source)
                        if _coconut_match_temp_4 is not None:  #36 (line in Coconut source)
                            _coconut_match_set_name_errors = _coconut_match_temp_4[0]  #36 (line in Coconut source)
                            if not _coconut_match_kwargs:  #36 (line in Coconut source)
                                _coconut_match_check_0 = True  #36 (line in Coconut source)
                if _coconut_match_check_0:  #36 (line in Coconut source)
                    errors = _coconut_match_set_name_errors  #36 (line in Coconut source)

                    return Errors(errors)  #36 (line in Coconut source)


            if _coconut_match_check_0 is False:  #33 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __fmap__[B]', _coconut_match_args, _coconut_match_kwargs)  #33 (line in Coconut source)




    if TYPE_CHECKING:  #38 (line in Coconut source)
        @_coconut_tco  #38 (line in Coconut source)
        def __bind__(self: _coconut.typing.Union[Errors[_coconut_typevar_A_0], Ok[_coconut_typevar_A_0]], func: _coconut.typing.Callable[[_coconut_typevar_A_0], Result[_coconut_typevar_B_2]]) -> Result[_coconut_typevar_B_2]:  # pyright: ignore[reportGeneralTypeIssues]  #38 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #38 (line in Coconut source)
                if _coconut.isinstance(self, Ok) or _coconut.isinstance(self, Errors):  #38 (line in Coconut source)
                    pass  #38 (line in Coconut source)
                else:  #38 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #38 (line in Coconut source)
            if _coconut.isinstance(self, Ok):  # type: ignore  #40 (line in Coconut source)
                x = self.x  # type: ignore  #40 (line in Coconut source)
                return (asTypeOf)(func(x), Ok(x))  # type: ignore  #40 (line in Coconut source)
            if _coconut.isinstance(self, Errors):  #41 (line in Coconut source)
                errors = self.errors  #41 (line in Coconut source)
                return Errors(errors)  #41 (line in Coconut source)

            raise _coconut.NotImplementedError  #38 (line in Coconut source)
    else:  #38 (line in Coconut source)
        @_coconut_tco  #38 (line in Coconut source)
        @_coconut_match_params('1 self, func')  #38 (line in Coconut source)
        def __bind__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #38 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #38 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #38 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #38 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #38 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #38 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #38 (line in Coconut source)
            if not _coconut_match_check_1:  # type: ignore  #40 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  # type: ignore  #40 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  # type: ignore  #40 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[0]  # type: ignore  #40 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  # type: ignore  #40 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_5, Ok):  # type: ignore  #40 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_data_fields(_coconut_match_temp_5, Ok, 'Ok', 1)  # type: ignore  #40 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_6  # type: ignore  #40 (line in Coconut source)
                        if _coconut_match_temp_7 is not None:  # type: ignore  #40 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_7[0]  # type: ignore  #40 (line in Coconut source)
                            if not _coconut_match_kwargs:  # type: ignore  #40 (line in Coconut source)
                                _coconut_match_check_1 = True  # type: ignore  #40 (line in Coconut source)
                if _coconut_match_check_1:  # type: ignore  #40 (line in Coconut source)
                    x = _coconut_match_set_name_x  # type: ignore  #40 (line in Coconut source)
                    func = _coconut_match_set_name_func  # type: ignore  #40 (line in Coconut source)

                    return _coconut_tail_call_of((asTypeOf))(func(x), Ok(x))  # type: ignore  #40 (line in Coconut source)

            if not _coconut_match_check_1:  #41 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #41 (line in Coconut source)
                if _coconut_match_args_len == 2:  #41 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0]  #41 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_8, Errors):  #41 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_data_fields(_coconut_match_temp_8, Errors, 'Errors', 1)  #41 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #41 (line in Coconut source)
                            _coconut_match_set_name_errors = _coconut_match_temp_9[0]  #41 (line in Coconut source)
                            if not _coconut_match_kwargs:  #41 (line in Coconut source)
                                _coconut_match_check_1 = True  #41 (line in Coconut source)
                if _coconut_match_check_1:  #41 (line in Coconut source)
                    errors = _coconut_match_set_name_errors  #41 (line in Coconut source)

                    return Errors(errors)  #41 (line in Coconut source)


            if _coconut_match_check_1 is False:  #38 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __bind__[B]', _coconut_match_args, _coconut_match_kwargs)  #38 (line in Coconut source)




    if TYPE_CHECKING:  #43 (line in Coconut source)
        def __alt__(self: _coconut.typing.Union[Errors[_coconut_typevar_A_0], Ok[_coconut_typevar_A_0]], other: Result[_coconut_typevar_B_3]) -> Result[_coconut.Union[_coconut_typevar_A_0, _coconut_typevar_B_3]]:  # pyright: ignore[reportGeneralTypeIssues]  #43 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #43 (line in Coconut source)
                if _coconut.isinstance(self, Ok) or _coconut.isinstance(self, Errors):  #43 (line in Coconut source)
                    pass  #43 (line in Coconut source)
                else:  #43 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #43 (line in Coconut source)
            if _coconut.isinstance(self, Ok):  #45 (line in Coconut source)
                x = self.x  #45 (line in Coconut source)
                return Ok(x)  #45 (line in Coconut source)
            if _coconut.isinstance(self, Errors) and _coconut.isinstance(other, Errors):  #46 (line in Coconut source)
                errors = self.errors  #46 (line in Coconut source)
                others = other.errors  #46 (line in Coconut source)
                return Errors(errors + others)  #46 (line in Coconut source)
            if _coconut.isinstance(self, Errors):  #47 (line in Coconut source)
                _coconut_case_other_0 = _coconut_sentinel  #47 (line in Coconut source)
                return _coconut_case_other_0  #47 (line in Coconut source)

            raise _coconut.NotImplementedError  #43 (line in Coconut source)
    else:  #43 (line in Coconut source)
        @_coconut_match_params('1 self, other')  #43 (line in Coconut source)
        def __alt__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #43 (line in Coconut source)

            _coconut_match_check_2 = False  # type: _coconut.bool  #43 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #43 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #43 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #43 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #43 (line in Coconut source)
            if not _coconut_match_check_2:  #45 (line in Coconut source)
                if _coconut_match_args_len == 2:  #45 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0]  #45 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_10, Ok):  #45 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_data_fields(_coconut_match_temp_10, Ok, 'Ok', 1)  #45 (line in Coconut source)
                        if _coconut_match_temp_11 is not None:  #45 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_11[0]  #45 (line in Coconut source)
                            if not _coconut_match_kwargs:  #45 (line in Coconut source)
                                _coconut_match_check_2 = True  #45 (line in Coconut source)
                if _coconut_match_check_2:  #45 (line in Coconut source)
                    x = _coconut_match_set_name_x  #45 (line in Coconut source)

                    return Ok(x)  #45 (line in Coconut source)

            if not _coconut_match_check_2:  #46 (line in Coconut source)
                if _coconut_match_args_len == 2:  #46 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[0]  #46 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[1]  #46 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_12, Errors)) and (_coconut.isinstance(_coconut_match_temp_13, Errors)):  #46 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_data_fields(_coconut_match_temp_12, Errors, 'Errors', 1)  #46 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_data_fields(_coconut_match_temp_13, Errors, 'Errors', 1)  #46 (line in Coconut source)
                        if (_coconut_match_temp_14 is not None) and (_coconut_match_temp_15 is not None):  #46 (line in Coconut source)
                            _coconut_match_set_name_errors = _coconut_match_temp_14[0]  #46 (line in Coconut source)
                            _coconut_match_set_name_others = _coconut_match_temp_15[0]  #46 (line in Coconut source)
                            if not _coconut_match_kwargs:  #46 (line in Coconut source)
                                _coconut_match_check_2 = True  #46 (line in Coconut source)
                if _coconut_match_check_2:  #46 (line in Coconut source)
                    errors = _coconut_match_set_name_errors  #46 (line in Coconut source)
                    others = _coconut_match_set_name_others  #46 (line in Coconut source)

                    return Errors(errors + others)  #46 (line in Coconut source)

            if not _coconut_match_check_2:  #47 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("other" in _coconut_match_kwargs)):  #47 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[0]  #47 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("other")  #47 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_16, Errors):  #47 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_data_fields(_coconut_match_temp_16, Errors, 'Errors', 1)  #47 (line in Coconut source)
                        _coconut_match_set_name_other = _coconut_match_temp_17  #47 (line in Coconut source)
                        if _coconut_match_temp_18 is not None:  #47 (line in Coconut source)
                            if not _coconut_match_kwargs:  #47 (line in Coconut source)
                                _coconut_match_check_2 = True  #47 (line in Coconut source)
                if _coconut_match_check_2:  #47 (line in Coconut source)
                    other = _coconut_match_set_name_other  #47 (line in Coconut source)

                    return other  #47 (line in Coconut source)


            if _coconut_match_check_2 is False:  #43 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __alt__[B]', _coconut_match_args, _coconut_match_kwargs)  #43 (line in Coconut source)




    if TYPE_CHECKING:  #49 (line in Coconut source)
        def __eq__(self: _coconut.typing.Union[Errors[_coconut_typevar_A_0], Ok[_coconut_typevar_A_0]], other: object) -> bool:  # pyright: ignore[reportGeneralTypeIssues]  #49 (line in Coconut source)

            if _coconut.isinstance(self, Ok) and _coconut.isinstance(other, Ok):  #51 (line in Coconut source)
                x = self.x  #51 (line in Coconut source)
                y = other.x  #51 (line in Coconut source)
                return x == y  #51 (line in Coconut source)
            if _coconut.isinstance(self, Errors) and _coconut.isinstance(other, Errors):  #52 (line in Coconut source)
                return True  #52 (line in Coconut source)
            return False  #53 (line in Coconut source)

    else:  #49 (line in Coconut source)
        @_coconut_match_params('2 self, other', {"other": 'object', "return": 'bool'}, classdict=_coconut.locals())  #49 (line in Coconut source)
        def __eq__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #49 (line in Coconut source)

            _coconut_match_check_3 = False  # type: _coconut.bool  #49 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #49 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #49 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #49 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #49 (line in Coconut source)
            if not _coconut_match_check_3:  #51 (line in Coconut source)
                if _coconut_match_args_len == 2:  #51 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[0]  #51 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_args[1]  #51 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_19, Ok)) and (_coconut.isinstance(_coconut_match_temp_20, Ok)):  #51 (line in Coconut source)
                        _coconut_match_temp_21 = _coconut_match_data_fields(_coconut_match_temp_19, Ok, 'Ok', 1)  #51 (line in Coconut source)
                        _coconut_match_temp_22 = _coconut_match_data_fields(_coconut_match_temp_20, Ok, 'Ok', 1)  #51 (line in Coconut source)
                        if (_coconut_match_temp_21 is not None) and (_coconut_match_temp_22 is not None):  #51 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_21[0]  #51 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_22[0]  #51 (line in Coconut source)
                            if not _coconut_match_kwargs:  #51 (line in Coconut source)
                                _coconut_match_check_3 = True  #51 (line in Coconut source)
                if _coconut_match_check_3:  #51 (line in Coconut source)
                    x = _coconut_match_set_name_x  #51 (line in Coconut source)
                    y = _coconut_match_set_name_y  #51 (line in Coconut source)

                    return x == y  #51 (line in Coconut source)

            if not _coconut_match_check_3:  #52 (line in Coconut source)
                if _coconut_match_args_len == 2:  #52 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_args[0]  #52 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[1]  #52 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_23, Errors)) and (_coconut.isinstance(_coconut_match_temp_24, Errors)):  #52 (line in Coconut source)
                        _coconut_match_temp_25 = _coconut_match_data_fields(_coconut_match_temp_23, Errors, 'Errors', 1)  #52 (line in Coconut source)
                        _coconut_match_temp_26 = _coconut_match_data_fields(_coconut_match_temp_24, Errors, 'Errors', 1)  #52 (line in Coconut source)
                        if (_coconut_match_temp_25 is not None) and (_coconut_match_temp_26 is not None):  #52 (line in Coconut source)
                            if not _coconut_match_kwargs:  #52 (line in Coconut source)
                                _coconut_match_check_3 = True  #52 (line in Coconut source)
                if _coconut_match_check_3:  #52 (line in Coconut source)

                    return True  #52 (line in Coconut source)

            if not _coconut_match_check_3:  #53 (line in Coconut source)
                if _coconut_match_args_len == 2:  #53 (line in Coconut source)
                    if not _coconut_match_kwargs:  #53 (line in Coconut source)
                        _coconut_match_check_3 = True  #53 (line in Coconut source)
                if _coconut_match_check_3:  #53 (line in Coconut source)

                    return False  #53 (line in Coconut source)


            if _coconut_match_check_3 is False:  #49 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __eq__', _coconut_match_args, _coconut_match_kwargs)  #49 (line in Coconut source)




    def __ne__(self: _coconut.typing.Union[Errors[_coconut_typevar_A_0], Ok[_coconut_typevar_A_0]], other: object) -> bool:  # pyright: ignore[reportGeneralTypeIssues]  #55 (line in Coconut source)
        return not self == other  #55 (line in Coconut source)


    __hash__ = None  # type: ignore  #57 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #12 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Result = _coconut.class_named(_coconut_py_str('Result'))(_coconut_union_Result)  #12 (line in Coconut source)
if TYPE_CHECKING:  #17 (line in Coconut source)
    class _coconut_data_fields_Errors(_coconut.typing.Tuple['T.List[Exception]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #17 (line in Coconut source)
        __match_args__ = ('errors',)  #17 (line in Coconut source)
        def __new__(cls, errors: 'T.List[Exception]') -> 'Errors[_coconut.typing.Any]':  #17 (line in Coconut source)
            raise _coconut.NotImplementedError()  #17 (line in Coconut source)
        @_coconut.property  #17 (line in Coconut source)
        def errors(self) -> 'T.List[Exception]':  #17 (line in Coconut source)
            raise _coconut.NotImplementedError()  #17 (line in Coconut source)
else:  #17 (line in Coconut source)
    class _coconut_data_fields_Errors(_coconut.NamedTuple("Errors", [("errors", 'T.List[Exception]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #17 (line in Coconut source)
        __slots__ = ()  #17 (line in Coconut source)
class Errors(_coconut_union_Result[_coconut_typevar_A_0], _coconut_data_fields_Errors[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #17 (line in Coconut source)
    __slots__ = ()  #17 (line in Coconut source)
    _coconut_is_data = True  #17 (line in Coconut source)
    __match_args__ = ('errors',)  #17 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #17 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #17 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #17 (line in Coconut source)
    if not TYPE_CHECKING:  #17 (line in Coconut source)
        errors: T.List[Exception]  #17 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #17 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #17 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #17 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #17 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #17 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #17 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (errors,) = _coconut.data_field_getters(1)  #17 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #17 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #17 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #17 (line in Coconut source)
        __iter_getitem__ = None  #17 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('errors',))  #17 (line in Coconut source)
if TYPE_CHECKING:  #18 (line in Coconut source)
    class _coconut_data_fields_Ok(_coconut.typing.Tuple['_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #18 (line in Coconut source)
        __match_args__ = ('x',)  #18 (line in Coconut source)
        def __new__(cls, x: '_coconut_typevar_A_0'):  #18 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #18 (line in Coconut source)
        @_coconut.property  #18 (line in Coconut source)
        def x(self) -> '_coconut_typevar_A_0':  #18 (line in Coconut source)
            raise _coconut.NotImplementedError()  #18 (line in Coconut source)
else:  #18 (line in Coconut source)
    class _coconut_data_fields_Ok(_coconut.NamedTuple("Ok", [("x", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #18 (line in Coconut source)
        __slots__ = ()  #18 (line in Coconut source)
class Ok(_coconut_union_Result[_coconut_typevar_A_0], _coconut_data_fields_Ok[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #18 (line in Coconut source)
    __slots__ = ()  #18 (line in Coconut source)
    _coconut_is_data = True  #18 (line in Coconut source)
    __match_args__ = ('x',)  #18 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #18 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #18 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #18 (line in Coconut source)
    if not TYPE_CHECKING:  #18 (line in Coconut source)
        x: _coconut_typevar_A_0  #18 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #18 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #18 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #18 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #18 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #18 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #18 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #18 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #18 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #18 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #18 (line in Coconut source)
        __iter_getitem__ = None  #18 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #18 (line in Coconut source)

if TYPE_CHECKING:  #12 (line in Coconut source)
    Result: _coconut.typing.TypeAlias = _coconut.typing.Union[Errors[_coconut_typevar_A_0], Ok[_coconut_typevar_A_0]]  #12 (line in Coconut source)
else:  #12 (line in Coconut source)
    _coconut_union_Result.__union_variants__ = (Errors, Ok)  #12 (line in Coconut source)
    _coconut_union_Result.__union__ = _coconut_union_Result  #12 (line in Coconut source)
    Result = _coconut_union_Result  #12 (line in Coconut source)

class ManyErrors(Exception):  #60 (line in Coconut source)
    """
    newtype ManyErrors = ManyErrors [SomeException]
    -- several exceptions as one
    """  #64 (line in Coconut source)
    @property  #65 (line in Coconut source)
    def errors(self) -> T.List[Exception]:  #66 (line in Coconut source)
        return self.args[0]  #66 (line in Coconut source)


    def __str__(self) -> str:  #68 (line in Coconut source)
        return "; ".join(_coconut.map(str, self.errors))  #68 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #68 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #68 (line in Coconut source)

__all__ = [  #71 (line in Coconut source)
    "Ok",  #72 (line in Coconut source)
    "Errors",  #73 (line in Coconut source)
    "Result",  #74 (line in Coconut source)
    "ManyErrors"]  #75 (line in Coconut source)
