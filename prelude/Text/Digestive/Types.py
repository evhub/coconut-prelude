#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x58243ef1

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Text/Digestive/Types.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.Digestive.Types: what the rest of Text.Digestive is made of.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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

from prelude.base.classes import Monadic  #7 (line in Coconut source)
from prelude.base.classes import asTypeOf  #7 (line in Coconut source)
from prelude.base.classes import mappend  #7 (line in Coconut source)

#: type Path = [Text]
if TYPE_CHECKING:  #10 (line in Coconut source)
    Path = _coconut.TypeAliasType("Path", 'T.Tuple[str, ...]')  # type: _coconut.typing.TypeAlias  #10 (line in Coconut source)
else:  #10 (line in Coconut source)
    Path = _coconut_type_alias('Path', 'T.Tuple[str, ...]', _coconut.globals())  #10 (line in Coconut source)



_coconut_typevar_V_0 = _coconut.typing.TypeVar("_coconut_typevar_V_0", infer_variance=True)  #13 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #13 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #26 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #31 (line in Coconut source)
if TYPE_CHECKING: _coconut_union_type_Result: 'Result[_coconut.typing.Any, _coconut.typing.Any]'  #13 (line in Coconut source)
class _coconut_union_Result(_coconut.union_base, Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_V_0, _coconut_typevar_A_0]):  #13 (line in Coconut source)
    """
    data Result v a = Success a | Error v
    -- like an Either, except that <*> joins the errors of both sides, for
    --  which they have to be a Monoid, such as a str or a list
    """  #18 (line in Coconut source)
    __slots__ = ()  #13 (line in Coconut source)
    if TYPE_CHECKING:  #13 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Result[_coconut.typing.Any, _coconut.typing.Any]], ...]]'  #13 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Result[_coconut.typing.Any, _coconut.typing.Any]]]'  #13 (line in Coconut source)
    else:  #13 (line in Coconut source)
        _coconut_union_variants = ('Success', 'Error')  #13 (line in Coconut source)

    @staticmethod  #23 (line in Coconut source)
    def __pure__(x: T.Any) -> Result[T.Any, T.Any]:  #24 (line in Coconut source)
        return Success(x)  #24 (line in Coconut source)


    if TYPE_CHECKING:  #26 (line in Coconut source)
        def __fmap__(self: _coconut.typing.Union[Success[_coconut_typevar_V_0, _coconut_typevar_A_0], Error[_coconut_typevar_V_0, _coconut_typevar_A_0]], func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> Result[_coconut_typevar_V_0, _coconut_typevar_B_0]:  # pyright: ignore[reportGeneralTypeIssues]  #26 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #26 (line in Coconut source)
                if _coconut.isinstance(self, Success) or _coconut.isinstance(self, Error):  #26 (line in Coconut source)
                    pass  #26 (line in Coconut source)
                else:  #26 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #26 (line in Coconut source)
            if _coconut.isinstance(self, Success):  #28 (line in Coconut source)
                x = self.x  #28 (line in Coconut source)
                return Success(func(x))  #28 (line in Coconut source)
            if _coconut.isinstance(self, Error):  #29 (line in Coconut source)
                err = self.error  #29 (line in Coconut source)
                return Error(err)  #29 (line in Coconut source)

            raise _coconut.NotImplementedError  #26 (line in Coconut source)
    else:  #26 (line in Coconut source)
        @_coconut_match_params('1 self, func')  #26 (line in Coconut source)
        def __fmap__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #26 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #26 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #26 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #26 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #26 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #26 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #26 (line in Coconut source)
            if not _coconut_match_check_0:  #28 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #28 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #28 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #28 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #28 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, Success):  #28 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_data_fields(_coconut_match_temp_0, Success, 'Success', 1)  #28 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_1  #28 (line in Coconut source)
                        if _coconut_match_temp_2 is not None:  #28 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_2[0]  #28 (line in Coconut source)
                            if not _coconut_match_kwargs:  #28 (line in Coconut source)
                                _coconut_match_check_0 = True  #28 (line in Coconut source)
                if _coconut_match_check_0:  #28 (line in Coconut source)
                    x = _coconut_match_set_name_x  #28 (line in Coconut source)
                    func = _coconut_match_set_name_func  #28 (line in Coconut source)

                    return Success(func(x))  #28 (line in Coconut source)

            if not _coconut_match_check_0:  #29 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #29 (line in Coconut source)
                if _coconut_match_args_len == 2:  #29 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0]  #29 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_3, Error):  #29 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_data_fields(_coconut_match_temp_3, Error, 'Error', 1)  #29 (line in Coconut source)
                        if _coconut_match_temp_4 is not None:  #29 (line in Coconut source)
                            _coconut_match_set_name_err = _coconut_match_temp_4[0]  #29 (line in Coconut source)
                            if not _coconut_match_kwargs:  #29 (line in Coconut source)
                                _coconut_match_check_0 = True  #29 (line in Coconut source)
                if _coconut_match_check_0:  #29 (line in Coconut source)
                    err = _coconut_match_set_name_err  #29 (line in Coconut source)

                    return Error(err)  #29 (line in Coconut source)


            if _coconut_match_check_0 is False:  #26 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __fmap__[B]', _coconut_match_args, _coconut_match_kwargs)  #26 (line in Coconut source)




    if TYPE_CHECKING:  #31 (line in Coconut source)
        def __bind__(self: _coconut.typing.Union[Success[_coconut_typevar_V_0, _coconut_typevar_A_0], Error[_coconut_typevar_V_0, _coconut_typevar_A_0]], func: _coconut.typing.Callable[[_coconut_typevar_A_0], Result[_coconut_typevar_V_0, _coconut_typevar_B_1]]) -> Result[_coconut_typevar_V_0, _coconut_typevar_B_1]:  # pyright: ignore[reportGeneralTypeIssues]  #31 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #31 (line in Coconut source)
                if _coconut.isinstance(self, Success) or _coconut.isinstance(self, Error):  #31 (line in Coconut source)
                    pass  #31 (line in Coconut source)
                else:  #31 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #31 (line in Coconut source)
            if _coconut.isinstance(self, Success):  #33 (line in Coconut source)
                x = self.x  #33 (line in Coconut source)
                return T.cast(T.Any, (asTypeOf)(func(x), Success(x)))  #33 (line in Coconut source)
            if _coconut.isinstance(self, Error):  #34 (line in Coconut source)
                err = self.error  #34 (line in Coconut source)
                return Error(err)  #34 (line in Coconut source)

            raise _coconut.NotImplementedError  #31 (line in Coconut source)
    else:  #31 (line in Coconut source)
        @_coconut_match_params('1 self, func')  #31 (line in Coconut source)
        def __bind__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #31 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #31 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #31 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #31 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #31 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #31 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #31 (line in Coconut source)
            if not _coconut_match_check_1:  #33 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #33 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #33 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[0]  #33 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #33 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_5, Success):  #33 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_data_fields(_coconut_match_temp_5, Success, 'Success', 1)  #33 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_6  #33 (line in Coconut source)
                        if _coconut_match_temp_7 is not None:  #33 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_7[0]  #33 (line in Coconut source)
                            if not _coconut_match_kwargs:  #33 (line in Coconut source)
                                _coconut_match_check_1 = True  #33 (line in Coconut source)
                if _coconut_match_check_1:  #33 (line in Coconut source)
                    x = _coconut_match_set_name_x  #33 (line in Coconut source)
                    func = _coconut_match_set_name_func  #33 (line in Coconut source)

                    return T.cast(T.Any, (asTypeOf)(func(x), Success(x)))  #33 (line in Coconut source)

            if not _coconut_match_check_1:  #34 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #34 (line in Coconut source)
                if _coconut_match_args_len == 2:  #34 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0]  #34 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_8, Error):  #34 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_data_fields(_coconut_match_temp_8, Error, 'Error', 1)  #34 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #34 (line in Coconut source)
                            _coconut_match_set_name_err = _coconut_match_temp_9[0]  #34 (line in Coconut source)
                            if not _coconut_match_kwargs:  #34 (line in Coconut source)
                                _coconut_match_check_1 = True  #34 (line in Coconut source)
                if _coconut_match_check_1:  #34 (line in Coconut source)
                    err = _coconut_match_set_name_err  #34 (line in Coconut source)

                    return Error(err)  #34 (line in Coconut source)


            if _coconut_match_check_1 is False:  #31 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __bind__[B]', _coconut_match_args, _coconut_match_kwargs)  #31 (line in Coconut source)




    if TYPE_CHECKING:  #36 (line in Coconut source)
        def __ap__(self: _coconut.typing.Union[Success[_coconut_typevar_V_0, _coconut_typevar_A_0], Error[_coconut_typevar_V_0, _coconut_typevar_A_0]], other: T.Any) -> Result[_coconut_typevar_V_0, T.Any]:  # pyright: ignore[reportGeneralTypeIssues]  #36 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #36 (line in Coconut source)
                if _coconut.isinstance(self, Error):  #36 (line in Coconut source)
                    pass  #36 (line in Coconut source)
                elif _coconut.isinstance(self, Success):  #36 (line in Coconut source)
                    _coconut.match_unhandled(self)  #36 (line in Coconut source)
                    if _coconut.isinstance(other, Success) or _coconut.isinstance(other, Error):  #36 (line in Coconut source)
                        pass  #36 (line in Coconut source)
                    else:  #36 (line in Coconut source)
                        _coconut.match_must_be_total(other)  #36 (line in Coconut source)
                else:  #36 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #36 (line in Coconut source)
            _coconut_case_item_0 = other  #38 (line in Coconut source)
            if _coconut.isinstance(self, Success) and _coconut.bool():  #38 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_0, Success)  #38 (line in Coconut source)
                f = self.x  #38 (line in Coconut source)
                x = _coconut_case_item_0.x  #38 (line in Coconut source)
                return Success(T.cast(T.Any, f)(x))  #38 (line in Coconut source)
            _coconut_case_item_1 = other  #39 (line in Coconut source)
            if _coconut.isinstance(self, Error) and _coconut.bool():  #39 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_1, Error)  #39 (line in Coconut source)
                _coconut_case_a_0 = self.error  #39 (line in Coconut source)
                _coconut_case_b_0 = _coconut_case_item_1.error  #39 (line in Coconut source)
                return Error((mappend)(_coconut_case_a_0, _coconut_case_b_0))  #39 (line in Coconut source)
            _coconut_case_item_2 = other  #40 (line in Coconut source)
            if _coconut.isinstance(self, Success) and _coconut.bool():  #40 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_2, Error)  #40 (line in Coconut source)
                _coconut_case_b_1 = _coconut_case_item_2.error  #40 (line in Coconut source)
                return Error(_coconut_case_b_1)  #40 (line in Coconut source)
            if _coconut.isinstance(self, Error):  #41 (line in Coconut source)
                _coconut_case_a_1 = self.error  #41 (line in Coconut source)
                return Error(_coconut_case_a_1)  #41 (line in Coconut source)


            raise _coconut.NotImplementedError  #36 (line in Coconut source)
    else:  #36 (line in Coconut source)
        @_coconut_match_params('2 self, other', {"other": 'T.Any', "return": 'Result[_coconut_typevar_V_0, T.Any]'}, classdict=_coconut.locals())  #36 (line in Coconut source)
        def __ap__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #36 (line in Coconut source)

            _coconut_match_check_2 = False  # type: _coconut.bool  #36 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #36 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #36 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #36 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #36 (line in Coconut source)
            if not _coconut_match_check_2:  #38 (line in Coconut source)
                if not TYPE_CHECKING:  #38 (line in Coconut source)
                    _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], Success)) if _coconut_match_args_len == 2 else False  #38 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0:  #38 (line in Coconut source)
                    if _coconut_match_args_len == 2:  #38 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_match_args[0]  #38 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_args[1]  #38 (line in Coconut source)
                        if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_10, Success))) and (_coconut.isinstance(_coconut_match_temp_11, Success)):  #38 (line in Coconut source)
                            _coconut_match_temp_12 = _coconut_match_data_fields(_coconut_match_temp_10, Success, 'Success', 1)  #38 (line in Coconut source)
                            _coconut_match_temp_13 = _coconut_match_data_fields(_coconut_match_temp_11, Success, 'Success', 1)  #38 (line in Coconut source)
                            if (_coconut_match_temp_12 is not None) and (_coconut_match_temp_13 is not None):  #38 (line in Coconut source)
                                _coconut_match_set_name_f = _coconut_match_temp_12[0]  #38 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_13[0]  #38 (line in Coconut source)
                                if not _coconut_match_kwargs:  #38 (line in Coconut source)
                                    _coconut_match_check_2 = True  #38 (line in Coconut source)
                    if _coconut_match_check_2:  #38 (line in Coconut source)
                        f = _coconut_match_set_name_f  #38 (line in Coconut source)
                        x = _coconut_match_set_name_x  #38 (line in Coconut source)

                        return Success(T.cast(T.Any, f)(x))  #38 (line in Coconut source)

            if not _coconut_match_check_2:  #39 (line in Coconut source)
                if not TYPE_CHECKING:  #39 (line in Coconut source)
                    _coconut_case_fact_1 = (_coconut.isinstance(_coconut_match_args[0], Error)) if _coconut_match_args_len == 2 else False  #39 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_1:  #39 (line in Coconut source)
                    if _coconut_match_args_len == 2:  #39 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_args[0]  #39 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_args[1]  #39 (line in Coconut source)
                        if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_14, Error))) and (_coconut.isinstance(_coconut_match_temp_15, Error)):  #39 (line in Coconut source)
                            _coconut_match_temp_16 = _coconut_match_data_fields(_coconut_match_temp_14, Error, 'Error', 1)  #39 (line in Coconut source)
                            _coconut_match_temp_17 = _coconut_match_data_fields(_coconut_match_temp_15, Error, 'Error', 1)  #39 (line in Coconut source)
                            if (_coconut_match_temp_16 is not None) and (_coconut_match_temp_17 is not None):  #39 (line in Coconut source)
                                _coconut_match_set_name_a = _coconut_match_temp_16[0]  #39 (line in Coconut source)
                                _coconut_match_set_name_b = _coconut_match_temp_17[0]  #39 (line in Coconut source)
                                if not _coconut_match_kwargs:  #39 (line in Coconut source)
                                    _coconut_match_check_2 = True  #39 (line in Coconut source)
                    if _coconut_match_check_2:  #39 (line in Coconut source)
                        a = _coconut_match_set_name_a  #39 (line in Coconut source)
                        b = _coconut_match_set_name_b  #39 (line in Coconut source)

                        return Error((mappend)(a, b))  #39 (line in Coconut source)

            if not _coconut_match_check_2:  #40 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0:  #40 (line in Coconut source)
                    if _coconut_match_args_len == 2:  #40 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_args[0]  #40 (line in Coconut source)
                        _coconut_match_temp_19 = _coconut_match_args[1]  #40 (line in Coconut source)
                        if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_18, Success))) and (_coconut.isinstance(_coconut_match_temp_19, Error)):  #40 (line in Coconut source)
                            _coconut_match_temp_20 = _coconut_match_data_fields(_coconut_match_temp_18, Success, 'Success', 1)  #40 (line in Coconut source)
                            _coconut_match_temp_21 = _coconut_match_data_fields(_coconut_match_temp_19, Error, 'Error', 1)  #40 (line in Coconut source)
                            if (_coconut_match_temp_20 is not None) and (_coconut_match_temp_21 is not None):  #40 (line in Coconut source)
                                _coconut_match_set_name_b = _coconut_match_temp_21[0]  #40 (line in Coconut source)
                                if not _coconut_match_kwargs:  #40 (line in Coconut source)
                                    _coconut_match_check_2 = True  #40 (line in Coconut source)
                    if _coconut_match_check_2:  #40 (line in Coconut source)
                        b = _coconut_match_set_name_b  #40 (line in Coconut source)

                        return Error(b)  #40 (line in Coconut source)

            if not _coconut_match_check_2:  #41 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_1:  #41 (line in Coconut source)
                    if _coconut_match_args_len == 2:  #41 (line in Coconut source)
                        _coconut_match_temp_22 = _coconut_match_args[0]  #41 (line in Coconut source)
                        if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_22, Error)):  #41 (line in Coconut source)
                            _coconut_match_temp_23 = _coconut_match_data_fields(_coconut_match_temp_22, Error, 'Error', 1)  #41 (line in Coconut source)
                            if _coconut_match_temp_23 is not None:  #41 (line in Coconut source)
                                _coconut_match_set_name_a = _coconut_match_temp_23[0]  #41 (line in Coconut source)
                                if not _coconut_match_kwargs:  #41 (line in Coconut source)
                                    _coconut_match_check_2 = True  #41 (line in Coconut source)
                    if _coconut_match_check_2:  #41 (line in Coconut source)
                        a = _coconut_match_set_name_a  #41 (line in Coconut source)

                        return Error(a)  #41 (line in Coconut source)



            if _coconut_match_check_2 is False:  #36 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __ap__', _coconut_match_args, _coconut_match_kwargs)  #36 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #13 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Result = _coconut.class_named(_coconut_py_str('Result'))(_coconut_union_Result)  #13 (line in Coconut source)
if TYPE_CHECKING:  #19 (line in Coconut source)
    class _coconut_data_fields_Success(_coconut.typing.Tuple['_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_V_0, _coconut_typevar_A_0]):  #19 (line in Coconut source)
        __match_args__ = ('x',)  #19 (line in Coconut source)
        def __new__(cls, x: '_coconut_typevar_A_0') -> 'Success[_coconut.typing.Any, _coconut_typevar_A_0]':  #19 (line in Coconut source)
            raise _coconut.NotImplementedError()  #19 (line in Coconut source)
        @_coconut.property  #19 (line in Coconut source)
        def x(self) -> '_coconut_typevar_A_0':  #19 (line in Coconut source)
            raise _coconut.NotImplementedError()  #19 (line in Coconut source)
else:  #19 (line in Coconut source)
    class _coconut_data_fields_Success(_coconut.NamedTuple("Success", [("x", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_V_0, _coconut_typevar_A_0]):  #19 (line in Coconut source)
        __slots__ = ()  #19 (line in Coconut source)
class Success(_coconut_union_Result[_coconut_typevar_V_0, _coconut_typevar_A_0], _coconut_data_fields_Success[_coconut_typevar_V_0, _coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #19 (line in Coconut source)
    __slots__ = ()  #19 (line in Coconut source)
    _coconut_is_data = True  #19 (line in Coconut source)
    __match_args__ = ('x',)  #19 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #19 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #19 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #19 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #19 (line in Coconut source)
    def __eq__(self, other):  #19 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #19 (line in Coconut source)
    def __hash__(self):  #19 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #19 (line in Coconut source)
    if not TYPE_CHECKING:  #19 (line in Coconut source)
        x: _coconut_typevar_A_0  #19 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #19 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #19 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #19 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #19 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #19 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #19 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #19 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #19 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #19 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #19 (line in Coconut source)
        __iter_getitem__ = None  #19 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #19 (line in Coconut source)
if TYPE_CHECKING:  #20 (line in Coconut source)
    class _coconut_data_fields_Error(_coconut.typing.Tuple['_coconut_typevar_V_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_V_0, _coconut_typevar_A_0]):  #20 (line in Coconut source)
        __match_args__ = ('error',)  #20 (line in Coconut source)
        def __new__(cls, error: '_coconut_typevar_V_0') -> 'Error[_coconut_typevar_V_0, _coconut.typing.Any]':  #20 (line in Coconut source)
            raise _coconut.NotImplementedError()  #20 (line in Coconut source)
        @_coconut.property  #20 (line in Coconut source)
        def error(self) -> '_coconut_typevar_V_0':  #20 (line in Coconut source)
            raise _coconut.NotImplementedError()  #20 (line in Coconut source)
else:  #20 (line in Coconut source)
    class _coconut_data_fields_Error(_coconut.NamedTuple("Error", [("error", '_coconut_typevar_V_0')]), _coconut.typing.Generic[_coconut_typevar_V_0, _coconut_typevar_A_0]):  #20 (line in Coconut source)
        __slots__ = ()  #20 (line in Coconut source)
class Error(_coconut_union_Result[_coconut_typevar_V_0, _coconut_typevar_A_0], _coconut_data_fields_Error[_coconut_typevar_V_0, _coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #20 (line in Coconut source)
    __slots__ = ()  #20 (line in Coconut source)
    _coconut_is_data = True  #20 (line in Coconut source)
    __match_args__ = ('error',)  #20 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #20 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #20 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #20 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #20 (line in Coconut source)
    def __eq__(self, other):  #20 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #20 (line in Coconut source)
    def __hash__(self):  #20 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #20 (line in Coconut source)
    if not TYPE_CHECKING:  #20 (line in Coconut source)
        error: _coconut_typevar_V_0  #20 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #20 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #20 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #20 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #20 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #20 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #20 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (error,) = _coconut.data_field_getters(1)  #20 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #20 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #20 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #20 (line in Coconut source)
        __iter_getitem__ = None  #20 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('error',))  #20 (line in Coconut source)

if TYPE_CHECKING:  #13 (line in Coconut source)
    Result: _coconut.typing.TypeAlias = _coconut.typing.Union[Success[_coconut_typevar_V_0, _coconut_typevar_A_0], Error[_coconut_typevar_V_0, _coconut_typevar_A_0]]  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    _coconut_union_Result.__union_variants__ = (Success, Error)  #13 (line in Coconut source)
    _coconut_union_Result.__union__ = _coconut_union_Result  #13 (line in Coconut source)
    Result = _coconut_union_Result  #13 (line in Coconut source)

if TYPE_CHECKING:  #44 (line in Coconut source)
    _coconut_typevar_V_1 = _coconut.typing.TypeVar("_coconut_typevar_V_1", infer_variance=True)  #44 (line in Coconut source)
    _coconut_typevar_W_0 = _coconut.typing.TypeVar("_coconut_typevar_W_0", infer_variance=True)  #44 (line in Coconut source)
    _coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #44 (line in Coconut source)
    def resultMapError(func: _coconut.typing.Callable[[_coconut_typevar_V_1], _coconut_typevar_W_0], result: Result[_coconut_typevar_V_1, _coconut_typevar_A_1]) -> Result[_coconut_typevar_W_0, _coconut_typevar_A_1]:  #44 (line in Coconut source)
        """
    resultMapError :: (v -> w) -> Result v a -> Result w a
    """  #44 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #44 (line in Coconut source)
            if _coconut.isinstance(result, Error) or _coconut.isinstance(result, Success):  #44 (line in Coconut source)
                pass  #44 (line in Coconut source)
            else:  #44 (line in Coconut source)
                _coconut.match_must_be_total(result)  #44 (line in Coconut source)
        if _coconut.isinstance(result, Error):  #49 (line in Coconut source)
            err = result.error  #49 (line in Coconut source)
            return Error(func(err))  #49 (line in Coconut source)
        if _coconut.isinstance(result, Success):  #50 (line in Coconut source)
            x = result.x  #50 (line in Coconut source)
            return Success(x)  #50 (line in Coconut source)


        raise _coconut.NotImplementedError  #44 (line in Coconut source)
else:  #44 (line in Coconut source)
    @_coconut_match_params('2 func, result')  #44 (line in Coconut source)
    def resultMapError(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #44 (line in Coconut source)
        """
    resultMapError :: (v -> w) -> Result v a -> Result w a
    """  #44 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #44 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #44 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #44 (line in Coconut source)
        if not _coconut_match_check_3:  #49 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #49 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #49 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[1]  #49 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, Error):  #49 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_data_fields(_coconut_match_temp_24, Error, 'Error', 1)  #49 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #49 (line in Coconut source)
                        _coconut_match_set_name_err = _coconut_match_temp_25[0]  #49 (line in Coconut source)
                        if not _coconut_match_kwargs:  #49 (line in Coconut source)
                            _coconut_match_check_3 = True  #49 (line in Coconut source)
            if _coconut_match_check_3:  #49 (line in Coconut source)
                func = _coconut_match_set_name_func  #49 (line in Coconut source)
                err = _coconut_match_set_name_err  #49 (line in Coconut source)

                return Error(func(err))  #49 (line in Coconut source)

        if not _coconut_match_check_3:  #50 (line in Coconut source)
            if _coconut_match_args_len == 2:  #50 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[1]  #50 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_26, Success):  #50 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_data_fields(_coconut_match_temp_26, Success, 'Success', 1)  #50 (line in Coconut source)
                    if _coconut_match_temp_27 is not None:  #50 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_27[0]  #50 (line in Coconut source)
                        if not _coconut_match_kwargs:  #50 (line in Coconut source)
                            _coconut_match_check_3 = True  #50 (line in Coconut source)
            if _coconut_match_check_3:  #50 (line in Coconut source)
                x = _coconut_match_set_name_x  #50 (line in Coconut source)

                return Success(x)  #50 (line in Coconut source)



        if _coconut_match_check_3 is False:  #44 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def resultMapError[V, W, A]', _coconut_match_args, _coconut_match_kwargs)  #44 (line in Coconut source)




def toPath(ref: str) -> Path:  #53 (line in Coconut source)
    """
    toPath :: Text -> Path
    -- "order.product" is ("order", "product")
    """  #57 (line in Coconut source)
    return tuple(_coconut.filter(None, ref.split(".")))  #58 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toPath)  #53 (line in Coconut source)


def fromPath(path: Path) -> str:  #61 (line in Coconut source)
    """
    fromPath :: Path -> Text
    """  #64 (line in Coconut source)
    return ".".join(path)  #65 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromPath)  #61 (line in Coconut source)


class _coconut_union_Method(_coconut.union_base):  #68 (line in Coconut source)
    """
    data Method = Get | Post
    """  #71 (line in Coconut source)
    __slots__ = ()  #68 (line in Coconut source)
    if TYPE_CHECKING:  #68 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Get], _coconut.typing.Type[Post]], ...]]'  #68 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Method]]'  #68 (line in Coconut source)
    else:  #68 (line in Coconut source)
        _coconut_union_variants = ('Get', 'Post')  #68 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Method = _coconut.class_named(_coconut_py_str('Method'))(_coconut_union_Method)  #68 (line in Coconut source)
class Get(_coconut_union_Method, _coconut.collections.namedtuple("Get", ()), _coconut.union_variant):  #72 (line in Coconut source)
    __slots__ = ()  #72 (line in Coconut source)
    _coconut_is_data = True  #72 (line in Coconut source)
    __match_args__ = ()  #72 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #72 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #72 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #72 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #72 (line in Coconut source)
    def __eq__(self, other):  #72 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #72 (line in Coconut source)
    def __hash__(self):  #72 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #72 (line in Coconut source)
    if not TYPE_CHECKING:  #72 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #72 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #72 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #72 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #72 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #72 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #72 (line in Coconut source)

class Post(_coconut_union_Method, _coconut.collections.namedtuple("Post", ()), _coconut.union_variant):  #73 (line in Coconut source)
    __slots__ = ()  #73 (line in Coconut source)
    _coconut_is_data = True  #73 (line in Coconut source)
    __match_args__ = ()  #73 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #73 (line in Coconut source)
    def __eq__(self, other):  #73 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #73 (line in Coconut source)
    def __hash__(self):  #73 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #73 (line in Coconut source)
    if not TYPE_CHECKING:  #73 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #73 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #73 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #73 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #73 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #73 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #73 (line in Coconut source)



if TYPE_CHECKING:  #68 (line in Coconut source)
    Method: _coconut.typing.TypeAlias = Get | Post  #68 (line in Coconut source)
else:  #68 (line in Coconut source)
    _coconut_union_Method.__union_variants__ = (Get, Post)  #68 (line in Coconut source)
    _coconut_union_Method.__union__ = _coconut_union_Method  #68 (line in Coconut source)
    Method = _coconut_union_Method  #68 (line in Coconut source)

class _coconut_union_FormInput(_coconut.union_base):  #76 (line in Coconut source)
    """
    data FormInput = TextInput Text | FileInput FilePath
    -- what a browser has sent for one element
    """  #80 (line in Coconut source)
    __slots__ = ()  #76 (line in Coconut source)
    if TYPE_CHECKING:  #76 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[TextInput], _coconut.typing.Type[FileInput]], ...]]'  #76 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_FormInput]]'  #76 (line in Coconut source)
    else:  #76 (line in Coconut source)
        _coconut_union_variants = ('TextInput', 'FileInput')  #76 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_FormInput = _coconut.class_named(_coconut_py_str('FormInput'))(_coconut_union_FormInput)  #76 (line in Coconut source)
class TextInput(_coconut_union_FormInput, _coconut.NamedTuple("TextInput", [("text", 'str')]), _coconut.union_variant):  #81 (line in Coconut source)
    __slots__ = ()  #81 (line in Coconut source)
    _coconut_is_data = True  #81 (line in Coconut source)
    __match_args__ = ('text',)  #81 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #81 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #81 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #81 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #81 (line in Coconut source)
    def __eq__(self, other):  #81 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #81 (line in Coconut source)
    def __hash__(self):  #81 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #81 (line in Coconut source)
    if not TYPE_CHECKING:  #81 (line in Coconut source)
        text: str  #81 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #81 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #81 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #81 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #81 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #81 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #81 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #81 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #81 (line in Coconut source)
class FileInput(_coconut_union_FormInput, _coconut.NamedTuple("FileInput", [("path", 'str')]), _coconut.union_variant):  #82 (line in Coconut source)
    __slots__ = ()  #82 (line in Coconut source)
    _coconut_is_data = True  #82 (line in Coconut source)
    __match_args__ = ('path',)  #82 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #82 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #82 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #82 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #82 (line in Coconut source)
    def __eq__(self, other):  #82 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #82 (line in Coconut source)
    def __hash__(self):  #82 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #82 (line in Coconut source)
    if not TYPE_CHECKING:  #82 (line in Coconut source)
        path: str  #82 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #82 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #82 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #82 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #82 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #82 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (path,) = _coconut.data_field_getters(1)  #82 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #82 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('path',))  #82 (line in Coconut source)


#: type Env m = Path -> m [FormInput]
#: -- where a form's input comes from
if TYPE_CHECKING:  #76 (line in Coconut source)
    FormInput: _coconut.typing.TypeAlias = TextInput | FileInput  #76 (line in Coconut source)
else:  #76 (line in Coconut source)
    _coconut_union_FormInput.__union_variants__ = (TextInput, FileInput)  #76 (line in Coconut source)
    _coconut_union_FormInput.__union__ = _coconut_union_FormInput  #76 (line in Coconut source)
    FormInput = _coconut_union_FormInput  #76 (line in Coconut source)

if TYPE_CHECKING:  #87 (line in Coconut source)
    Env = _coconut.TypeAliasType("Env", '_coconut.typing.Callable[[Path], T.Any]')  # type: _coconut.typing.TypeAlias  #87 (line in Coconut source)
else:  #87 (line in Coconut source)
    Env = _coconut_type_alias('Env', '_coconut.typing.Callable[[Path], T.Any]', _coconut.globals())  #87 (line in Coconut source)



__all__ = [  #90 (line in Coconut source)
    "Result",  #91 (line in Coconut source)
    "Success",  #92 (line in Coconut source)
    "Error",  #93 (line in Coconut source)
    "resultMapError",  #94 (line in Coconut source)
    "Path",  #95 (line in Coconut source)
    "toPath",  #96 (line in Coconut source)
    "fromPath",  #97 (line in Coconut source)
    "Method",  #98 (line in Coconut source)
    "Get",  #99 (line in Coconut source)
    "Post",  #100 (line in Coconut source)
    "FormInput",  #101 (line in Coconut source)
    "TextInput",  #102 (line in Coconut source)
    "FileInput",  #103 (line in Coconut source)
    "Env"]  #104 (line in Coconut source)
