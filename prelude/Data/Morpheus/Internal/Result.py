#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x9b488aa4

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../prelude-source/Data/Morpheus/Internal/Result.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Morpheus.Internal.Result: results that collect errors and warnings. What's
done by itself, as by traverse or `<*>`, has all of its errors reported, and
only what needs another thing's result isn't tried after that one failed.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

from prelude.base.classes import Monadic  #9 (line in Coconut source)
from prelude.base.classes import asTypeOf  #9 (line in Coconut source)
from prelude.base.types import Either  #10 (line in Coconut source)
from prelude.base.types import Left  #10 (line in Coconut source)
from prelude.base.types import Right  #10 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Error import GQLError  #11 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Error import asError  #11 (line in Coconut source)


_coconut_typevar_E_0 = _coconut.typing.TypeVar("_coconut_typevar_E_0", infer_variance=True)  #14 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #14 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #26 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #34 (line in Coconut source)
_coconut_typevar_E2_0 = _coconut.typing.TypeVar("_coconut_typevar_E2_0", infer_variance=True)  #48 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #48 (line in Coconut source)
if TYPE_CHECKING: _coconut_union_type_Result: 'Result[_coconut.typing.Any, _coconut.typing.Any]'  #14 (line in Coconut source)
class _coconut_union_Result(_coconut.union_base, Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_E_0, _coconut_typevar_A_0]):  #14 (line in Coconut source)
    """
    data Result err a
      = Success {result :: a, warnings :: [err]}
      | Failure {errors :: NonEmpty err}
    -- of which there's always at least one
    """  #20 (line in Coconut source)
    __slots__ = ()  #14 (line in Coconut source)
    if TYPE_CHECKING:  #14 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Result[_coconut.typing.Any, _coconut.typing.Any]], ...]]'  #14 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Result[_coconut.typing.Any, _coconut.typing.Any]]]'  #14 (line in Coconut source)
    else:  #14 (line in Coconut source)
        _coconut_union_variants = ('Success', 'Failure')  #14 (line in Coconut source)

    @staticmethod  #25 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_0) -> Result[T.Any, _coconut_typevar_B_0]:  #26 (line in Coconut source)
        return Success(x)  #26 (line in Coconut source)


    @staticmethod  #28 (line in Coconut source)
    @_coconut_tco  #29 (line in Coconut source)
    def __fail__(msg: str) -> Result[GQLError, T.Any]:  #29 (line in Coconut source)
        return _coconut_tail_call_of(failed)(msg)  #29 (line in Coconut source)


    @staticmethod  #31 (line in Coconut source)
    def __throwError__(err: T.Any) -> Result:  #32 (line in Coconut source)
        return Failure([err,])  #32 (line in Coconut source)


    if TYPE_CHECKING:  #34 (line in Coconut source)
        def __fmap__(self: _coconut.typing.Union[Success[_coconut_typevar_E_0, _coconut_typevar_A_0], Failure[_coconut_typevar_E_0, _coconut_typevar_A_0]], func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_1]) -> Result[_coconut_typevar_E_0, _coconut_typevar_B_1]:  # pyright: ignore[reportGeneralTypeIssues]  #34 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #34 (line in Coconut source)
                if _coconut.isinstance(self, Success) or _coconut.isinstance(self, Failure):  #34 (line in Coconut source)
                    pass  #34 (line in Coconut source)
                else:  #34 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #34 (line in Coconut source)
            if _coconut.isinstance(self, Success):  #36 (line in Coconut source)
                x = self.result  #36 (line in Coconut source)
                warnings = self.warnings  #36 (line in Coconut source)
                return Success(func(x), warnings)  #36 (line in Coconut source)
            if _coconut.isinstance(self, Failure):  #37 (line in Coconut source)
                errors = self.errors  #37 (line in Coconut source)
                return Failure(errors)  #37 (line in Coconut source)

            raise _coconut.NotImplementedError  #34 (line in Coconut source)
    else:  #34 (line in Coconut source)
        @_coconut_match_params('1 self, func')  #34 (line in Coconut source)
        def __fmap__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #34 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #34 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #34 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #34 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #34 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #34 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #34 (line in Coconut source)
            if not _coconut_match_check_0:  #36 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #36 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #36 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #36 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #36 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, Success):  #36 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_data_fields(_coconut_match_temp_0, Success, 'Success', 2)  #36 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_1  #36 (line in Coconut source)
                        if _coconut_match_temp_2 is not None:  #36 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_2[0]  #36 (line in Coconut source)
                            _coconut_match_set_name_warnings = _coconut_match_temp_2[1]  #36 (line in Coconut source)
                            if not _coconut_match_kwargs:  #36 (line in Coconut source)
                                _coconut_match_check_0 = True  #36 (line in Coconut source)
                if _coconut_match_check_0:  #36 (line in Coconut source)
                    x = _coconut_match_set_name_x  #36 (line in Coconut source)
                    warnings = _coconut_match_set_name_warnings  #36 (line in Coconut source)
                    func = _coconut_match_set_name_func  #36 (line in Coconut source)

                    return Success(func(x), warnings)  #36 (line in Coconut source)

            if not _coconut_match_check_0:  #37 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #37 (line in Coconut source)
                if _coconut_match_args_len == 2:  #37 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0]  #37 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_3, Failure):  #37 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_data_fields(_coconut_match_temp_3, Failure, 'Failure', 1)  #37 (line in Coconut source)
                        if _coconut_match_temp_4 is not None:  #37 (line in Coconut source)
                            _coconut_match_set_name_errors = _coconut_match_temp_4[0]  #37 (line in Coconut source)
                            if not _coconut_match_kwargs:  #37 (line in Coconut source)
                                _coconut_match_check_0 = True  #37 (line in Coconut source)
                if _coconut_match_check_0:  #37 (line in Coconut source)
                    errors = _coconut_match_set_name_errors  #37 (line in Coconut source)

                    return Failure(errors)  #37 (line in Coconut source)


            if _coconut_match_check_0 is False:  #34 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __fmap__[B]', _coconut_match_args, _coconut_match_kwargs)  #34 (line in Coconut source)




    if TYPE_CHECKING:  #39 (line in Coconut source)
        def __ap__(self: _coconut.typing.Union[Success[_coconut_typevar_E_0, _coconut_typevar_A_0], Failure[_coconut_typevar_E_0, _coconut_typevar_A_0]], other: Result[T.Any, T.Any]) -> Result[_coconut_typevar_E_0, T.Any]:  # pyright: ignore[reportGeneralTypeIssues]  #39 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #39 (line in Coconut source)
                if _coconut.isinstance(self, Success):  #39 (line in Coconut source)
                    if _coconut.isinstance(other, Success) or _coconut.isinstance(other, Failure):  #39 (line in Coconut source)
                        pass  #39 (line in Coconut source)
                    else:  #39 (line in Coconut source)
                        _coconut.match_must_be_total(other)  #39 (line in Coconut source)
                elif _coconut.isinstance(self, Failure):  #39 (line in Coconut source)
                    _coconut.match_unhandled(self)  #39 (line in Coconut source)
                    if _coconut.isinstance(other, Failure) or _coconut.isinstance(other, Success):  #39 (line in Coconut source)
                        pass  #39 (line in Coconut source)
                    else:  #39 (line in Coconut source)
                        _coconut.match_must_be_total(other)  #39 (line in Coconut source)
                else:  #39 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #39 (line in Coconut source)
            _coconut_case_item_0 = other  #41 (line in Coconut source)
            if _coconut.isinstance(self, Success) and _coconut.bool():  #41 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_0, Success)  #41 (line in Coconut source)
                f = self.result  #41 (line in Coconut source)
                w1 = self.warnings  #41 (line in Coconut source)
                x = _coconut_case_item_0.result  #41 (line in Coconut source)
                w2 = _coconut_case_item_0.warnings  #41 (line in Coconut source)
                return Success(  #41 (line in Coconut source)
                    T.cast(T.Any, f)(x), (*w1, *w2))  #42 (line in Coconut source)
            _coconut_case_item_1 = other  #44 (line in Coconut source)
            if _coconut.isinstance(self, Failure) and _coconut.bool():  #44 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_1, Failure)  #44 (line in Coconut source)
                e1 = self.errors  #44 (line in Coconut source)
                e2 = _coconut_case_item_1.errors  #44 (line in Coconut source)
                return Failure([*e1, *e2])  #44 (line in Coconut source)
            _coconut_case_item_2 = other  #45 (line in Coconut source)
            if _coconut.isinstance(self, Failure) and _coconut.bool():  #45 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_2, Success)  #45 (line in Coconut source)
                _coconut_case_errors_0 = self.errors  #45 (line in Coconut source)
                _coconut_case_w_0 = _coconut_case_item_2.warnings  #45 (line in Coconut source)
                return Failure([*_coconut_case_errors_0, *_coconut_case_w_0])  #45 (line in Coconut source)
            _coconut_case_item_3 = other  #46 (line in Coconut source)
            if _coconut.isinstance(self, Success) and _coconut.bool():  #46 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_3, Failure)  #46 (line in Coconut source)
                _coconut_case_w_1 = self.warnings  #46 (line in Coconut source)
                _coconut_case_errors_1 = _coconut_case_item_3.errors  #46 (line in Coconut source)
                return Failure([*_coconut_case_errors_1, *_coconut_case_w_1])  #46 (line in Coconut source)

            raise _coconut.NotImplementedError  #39 (line in Coconut source)
    else:  #39 (line in Coconut source)
        @_coconut_match_params('2 self, other', {"other": 'Result[T.Any, T.Any]', "return": 'Result[_coconut_typevar_E_0, T.Any]'}, classdict=_coconut.locals())  #39 (line in Coconut source)
        def __ap__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #39 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #39 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #39 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #39 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #39 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #39 (line in Coconut source)
            if not _coconut_match_check_1:  #41 (line in Coconut source)
                if not TYPE_CHECKING:  #41 (line in Coconut source)
                    _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], Success)) if _coconut_match_args_len == 2 else False  #41 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0:  #41 (line in Coconut source)
                    if _coconut_match_args_len == 2:  #41 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_args[0]  #41 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_args[1]  #41 (line in Coconut source)
                        if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_5, Success))) and (_coconut.isinstance(_coconut_match_temp_6, Success)):  #41 (line in Coconut source)
                            _coconut_match_temp_7 = _coconut_match_data_fields(_coconut_match_temp_5, Success, 'Success', 2)  #41 (line in Coconut source)
                            _coconut_match_temp_8 = _coconut_match_data_fields(_coconut_match_temp_6, Success, 'Success', 2)  #41 (line in Coconut source)
                            if (_coconut_match_temp_7 is not None) and (_coconut_match_temp_8 is not None):  #41 (line in Coconut source)
                                _coconut_match_set_name_f = _coconut_match_temp_7[0]  #41 (line in Coconut source)
                                _coconut_match_set_name_w1 = _coconut_match_temp_7[1]  #41 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_8[0]  #41 (line in Coconut source)
                                _coconut_match_set_name_w2 = _coconut_match_temp_8[1]  #41 (line in Coconut source)
                                if not _coconut_match_kwargs:  #41 (line in Coconut source)
                                    _coconut_match_check_1 = True  #41 (line in Coconut source)
                    if _coconut_match_check_1:  #41 (line in Coconut source)
                        f = _coconut_match_set_name_f  #41 (line in Coconut source)
                        w1 = _coconut_match_set_name_w1  #41 (line in Coconut source)
                        x = _coconut_match_set_name_x  #41 (line in Coconut source)
                        w2 = _coconut_match_set_name_w2  #41 (line in Coconut source)

                        return Success(  #41 (line in Coconut source)
                            T.cast(T.Any, f)(x), (*w1, *w2))  #42 (line in Coconut source)

            if not _coconut_match_check_1:  #44 (line in Coconut source)
                if not TYPE_CHECKING:  #44 (line in Coconut source)
                    _coconut_case_fact_1 = (_coconut.isinstance(_coconut_match_args[0], Failure)) if _coconut_match_args_len == 2 else False  #44 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_1:  #44 (line in Coconut source)
                    if _coconut_match_args_len == 2:  #44 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_args[0]  #44 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_match_args[1]  #44 (line in Coconut source)
                        if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_9, Failure))) and (_coconut.isinstance(_coconut_match_temp_10, Failure)):  #44 (line in Coconut source)
                            _coconut_match_temp_11 = _coconut_match_data_fields(_coconut_match_temp_9, Failure, 'Failure', 1)  #44 (line in Coconut source)
                            _coconut_match_temp_12 = _coconut_match_data_fields(_coconut_match_temp_10, Failure, 'Failure', 1)  #44 (line in Coconut source)
                            if (_coconut_match_temp_11 is not None) and (_coconut_match_temp_12 is not None):  #44 (line in Coconut source)
                                _coconut_match_set_name_e1 = _coconut_match_temp_11[0]  #44 (line in Coconut source)
                                _coconut_match_set_name_e2 = _coconut_match_temp_12[0]  #44 (line in Coconut source)
                                if not _coconut_match_kwargs:  #44 (line in Coconut source)
                                    _coconut_match_check_1 = True  #44 (line in Coconut source)
                    if _coconut_match_check_1:  #44 (line in Coconut source)
                        e1 = _coconut_match_set_name_e1  #44 (line in Coconut source)
                        e2 = _coconut_match_set_name_e2  #44 (line in Coconut source)

                        return Failure([*e1, *e2])  #44 (line in Coconut source)

            if not _coconut_match_check_1:  #45 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_1:  #45 (line in Coconut source)
                    if _coconut_match_args_len == 2:  #45 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_args[0]  #45 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_args[1]  #45 (line in Coconut source)
                        if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_13, Failure))) and (_coconut.isinstance(_coconut_match_temp_14, Success)):  #45 (line in Coconut source)
                            _coconut_match_temp_15 = _coconut_match_data_fields(_coconut_match_temp_13, Failure, 'Failure', 1)  #45 (line in Coconut source)
                            _coconut_match_temp_16 = _coconut_match_data_fields(_coconut_match_temp_14, Success, 'Success', 2)  #45 (line in Coconut source)
                            if (_coconut_match_temp_15 is not None) and (_coconut_match_temp_16 is not None):  #45 (line in Coconut source)
                                _coconut_match_set_name_errors = _coconut_match_temp_15[0]  #45 (line in Coconut source)
                                _coconut_match_set_name_w = _coconut_match_temp_16[1]  #45 (line in Coconut source)
                                if not _coconut_match_kwargs:  #45 (line in Coconut source)
                                    _coconut_match_check_1 = True  #45 (line in Coconut source)
                    if _coconut_match_check_1:  #45 (line in Coconut source)
                        errors = _coconut_match_set_name_errors  #45 (line in Coconut source)
                        w = _coconut_match_set_name_w  #45 (line in Coconut source)

                        return Failure([*errors, *w])  #45 (line in Coconut source)

            if not _coconut_match_check_1:  #46 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0:  #46 (line in Coconut source)
                    if _coconut_match_args_len == 2:  #46 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut_match_args[0]  #46 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_args[1]  #46 (line in Coconut source)
                        if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_17, Success))) and (_coconut.isinstance(_coconut_match_temp_18, Failure)):  #46 (line in Coconut source)
                            _coconut_match_temp_19 = _coconut_match_data_fields(_coconut_match_temp_17, Success, 'Success', 2)  #46 (line in Coconut source)
                            _coconut_match_temp_20 = _coconut_match_data_fields(_coconut_match_temp_18, Failure, 'Failure', 1)  #46 (line in Coconut source)
                            if (_coconut_match_temp_19 is not None) and (_coconut_match_temp_20 is not None):  #46 (line in Coconut source)
                                _coconut_match_set_name_w = _coconut_match_temp_19[1]  #46 (line in Coconut source)
                                _coconut_match_set_name_errors = _coconut_match_temp_20[0]  #46 (line in Coconut source)
                                if not _coconut_match_kwargs:  #46 (line in Coconut source)
                                    _coconut_match_check_1 = True  #46 (line in Coconut source)
                    if _coconut_match_check_1:  #46 (line in Coconut source)
                        w = _coconut_match_set_name_w  #46 (line in Coconut source)
                        errors = _coconut_match_set_name_errors  #46 (line in Coconut source)

                        return Failure([*errors, *w])  #46 (line in Coconut source)


            if _coconut_match_check_1 is False:  #39 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __ap__', _coconut_match_args, _coconut_match_kwargs)  #39 (line in Coconut source)




    if TYPE_CHECKING:  #48 (line in Coconut source)
        @_coconut_tco  #48 (line in Coconut source)
        def __bind__(self: _coconut.typing.Union[Success[_coconut_typevar_E_0, _coconut_typevar_A_0], Failure[_coconut_typevar_E_0, _coconut_typevar_A_0]], func: _coconut.typing.Callable[[_coconut_typevar_A_0], Result[_coconut_typevar_E2_0, _coconut_typevar_B_2]]) -> Result[_coconut.Union[_coconut_typevar_E_0, _coconut_typevar_E2_0], _coconut_typevar_B_2]:  # pyright: ignore[reportGeneralTypeIssues]  #48 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #48 (line in Coconut source)
                if _coconut.isinstance(self, Success) or _coconut.isinstance(self, Failure):  #48 (line in Coconut source)
                    pass  #48 (line in Coconut source)
                else:  #48 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #48 (line in Coconut source)
            if _coconut.isinstance(self, Success) and _coconut.isinstance(self.warnings, _coconut.abc.Sequence) and not _coconut.isinstance(self.warnings, (_coconut.str, _coconut.bytes)) and _coconut.len(self.warnings) == 0 and _coconut.bool():  #50 (line in Coconut source)
                _coconut_case_x_0 = self.result  #50 (line in Coconut source)
                return asResult(func(_coconut_case_x_0))  #50 (line in Coconut source)
            if _coconut.isinstance(self, Success):  #51 (line in Coconut source)
                _coconut_case_x_1 = self.result  #51 (line in Coconut source)
                w1 = self.warnings  #51 (line in Coconut source)
                _coconut_case_match_to_0 = asResult(func(_coconut_case_x_1))  #52 (line in Coconut source)
                _coconut_case_match_check_0 = False  # type: _coconut.bool  #53 (line in Coconut source)
                if TYPE_CHECKING:  #53 (line in Coconut source)
                    _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #53 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut.unmatched  #53 (line in Coconut source)
                    _coconut_match_set_name_w2 = _coconut.unmatched  #53 (line in Coconut source)
                    y = _coconut.unmatched  #53 (line in Coconut source)
                    w2 = _coconut.unmatched  #53 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, Success):  #53 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_data_fields(_coconut_case_match_to_0, Success, 'Success', 2)  #53 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #53 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_21[0]  #53 (line in Coconut source)
                        _coconut_match_set_name_w2 = _coconut_match_temp_21[1]  #53 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #53 (line in Coconut source)
                if _coconut_case_match_check_0:  #53 (line in Coconut source)
                    y = _coconut_match_set_name_y  #53 (line in Coconut source)
                    w2 = _coconut_match_set_name_w2  #53 (line in Coconut source)
                if _coconut_case_match_check_0 is True:  #53 (line in Coconut source)
                    return Success(y, T.cast(T.Any, (*w1, *w2)))  #53 (line in Coconut source)
                if _coconut_case_match_check_0 is False:  #54 (line in Coconut source)
                    if TYPE_CHECKING:  #54 (line in Coconut source)
                        _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #54 (line in Coconut source)
                        _coconut_match_set_name_errors = _coconut.unmatched  #54 (line in Coconut source)
                        _coconut_case_errors_2 = _coconut.unmatched  #54 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_0, Failure):  #54 (line in Coconut source)
                        _coconut_match_temp_22 = _coconut_match_data_fields(_coconut_case_match_to_0, Failure, 'Failure', 1)  #54 (line in Coconut source)
                        if _coconut_match_temp_22 is not None:  #54 (line in Coconut source)
                            _coconut_match_set_name_errors = _coconut_match_temp_22[0]  #54 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #54 (line in Coconut source)
                    if _coconut_case_match_check_0:  #54 (line in Coconut source)
                        _coconut_case_errors_2 = _coconut_match_set_name_errors  #54 (line in Coconut source)
                    if _coconut_case_match_check_0 is True:  #54 (line in Coconut source)
                        return Failure(T.cast(T.Any, [*_coconut_case_errors_2, *w1]))  #54 (line in Coconut source)
                if _coconut_case_match_check_0 is False:  #52 (line in Coconut source)
                    if TYPE_CHECKING:  #52 (line in Coconut source)
                        _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #52 (line in Coconut source)
                        if _coconut.isinstance(_coconut_case_match_to_0, Success) or _coconut.isinstance(_coconut_case_match_to_0, Failure):  #52 (line in Coconut source)
                            _coconut.match_already_handled()  #52 (line in Coconut source)
                        else:  #52 (line in Coconut source)
                            _coconut.match_must_be_total(_coconut_case_match_to_0)  #52 (line in Coconut source)
                            _coconut.match_unhandled(_coconut_case_match_to_0)  #52 (line in Coconut source)

                raise _coconut_MatchError('match asResult(func(x)):', _coconut_case_match_to_0)  #52 (line in Coconut source)

            if _coconut.isinstance(self, Failure):  #55 (line in Coconut source)
                _coconut_case_errors_3 = self.errors  #55 (line in Coconut source)
                return Failure(_coconut_case_errors_3)  #55 (line in Coconut source)

            raise _coconut.NotImplementedError  #48 (line in Coconut source)
    else:  #48 (line in Coconut source)
        @_coconut_tco  #48 (line in Coconut source)
        @_coconut_match_params('1 self, func')  #48 (line in Coconut source)
        def __bind__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #48 (line in Coconut source)

            _coconut_match_check_2 = False  # type: _coconut.bool  #48 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #48 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #48 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #48 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #48 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #48 (line in Coconut source)
            if not _coconut_match_check_2:  #50 (line in Coconut source)
                if not TYPE_CHECKING:  #50 (line in Coconut source)
                    _coconut_case_fact_2 = (_coconut.isinstance(_coconut_match_args[0], Success)) if 1 <= _coconut_match_args_len <= 2 else False  #50 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_2:  #50 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #50 (line in Coconut source)
                    if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #50 (line in Coconut source)
                        _coconut_match_temp_23 = _coconut_match_args[0]  #50 (line in Coconut source)
                        _coconut_match_temp_24 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #50 (line in Coconut source)
                        if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_23, Success)):  #50 (line in Coconut source)
                            _coconut_match_temp_25 = _coconut_match_data_fields(_coconut_match_temp_23, Success, 'Success', 2)  #50 (line in Coconut source)
                            _coconut_match_set_name_func = _coconut_match_temp_24  #50 (line in Coconut source)
                            if _coconut_match_temp_25 is not None:  #50 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_25[0]  #50 (line in Coconut source)
                                _coconut_match_temp_26 = _coconut_match_temp_25[1]  #50 (line in Coconut source)
                                if ((_coconut.isinstance(_coconut_match_temp_26, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_26, _coconut.list) or _coconut.isinstance(_coconut_match_temp_26, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_26, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_26) == 0):  #50 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #50 (line in Coconut source)
                                        _coconut_match_check_2 = True  #50 (line in Coconut source)
                    if _coconut_match_check_2:  #50 (line in Coconut source)
                        x = _coconut_match_set_name_x  #50 (line in Coconut source)
                        func = _coconut_match_set_name_func  #50 (line in Coconut source)
                        if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_26, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_26, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_26, _coconut.str_like_types)):  #50 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(Success(x, ()), func)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #50 (line in Coconut source)

                        return _coconut_tail_call_of(asResult)(func(x))  #50 (line in Coconut source)

            if not _coconut_match_check_2:  #51 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_2:  #51 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #51 (line in Coconut source)
                    if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #51 (line in Coconut source)
                        _coconut_match_temp_27 = _coconut_match_args[0]  #51 (line in Coconut source)
                        _coconut_match_temp_28 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #51 (line in Coconut source)
                        if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_27, Success)):  #51 (line in Coconut source)
                            _coconut_match_temp_29 = _coconut_match_data_fields(_coconut_match_temp_27, Success, 'Success', 2)  #51 (line in Coconut source)
                            _coconut_match_set_name_func = _coconut_match_temp_28  #51 (line in Coconut source)
                            if _coconut_match_temp_29 is not None:  #51 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_29[0]  #51 (line in Coconut source)
                                _coconut_match_set_name_w1 = _coconut_match_temp_29[1]  #51 (line in Coconut source)
                                if not _coconut_match_kwargs:  #51 (line in Coconut source)
                                    _coconut_match_check_2 = True  #51 (line in Coconut source)
                    if _coconut_match_check_2:  #51 (line in Coconut source)
                        x = _coconut_match_set_name_x  #51 (line in Coconut source)
                        w1 = _coconut_match_set_name_w1  #51 (line in Coconut source)
                        func = _coconut_match_set_name_func  #51 (line in Coconut source)

                        _coconut_case_match_to_0 = asResult(func(x))  #52 (line in Coconut source)
                        _coconut_case_match_check_0 = False  # type: _coconut.bool  #53 (line in Coconut source)
                        if TYPE_CHECKING:  #53 (line in Coconut source)
                            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #53 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut.unmatched  #53 (line in Coconut source)
                            _coconut_match_set_name_w2 = _coconut.unmatched  #53 (line in Coconut source)
                            y = _coconut.unmatched  #53 (line in Coconut source)
                            w2 = _coconut.unmatched  #53 (line in Coconut source)
                        if _coconut.isinstance(_coconut_case_match_to_0, Success):  #53 (line in Coconut source)
                            _coconut_match_temp_21 = _coconut_match_data_fields(_coconut_case_match_to_0, Success, 'Success', 2)  #53 (line in Coconut source)
                            if _coconut_match_temp_21 is not None:  #53 (line in Coconut source)
                                _coconut_match_set_name_y = _coconut_match_temp_21[0]  #53 (line in Coconut source)
                                _coconut_match_set_name_w2 = _coconut_match_temp_21[1]  #53 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #53 (line in Coconut source)
                        if _coconut_case_match_check_0:  #53 (line in Coconut source)
                            y = _coconut_match_set_name_y  #53 (line in Coconut source)
                            w2 = _coconut_match_set_name_w2  #53 (line in Coconut source)
                        if _coconut_case_match_check_0 is True:  #53 (line in Coconut source)
                            return Success(y, T.cast(T.Any, (*w1, *w2)))  #53 (line in Coconut source)
                        if _coconut_case_match_check_0 is False:  #54 (line in Coconut source)
                            if TYPE_CHECKING:  #54 (line in Coconut source)
                                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #54 (line in Coconut source)
                                _coconut_match_set_name_errors = _coconut.unmatched  #54 (line in Coconut source)
                                errors = _coconut.unmatched  #54 (line in Coconut source)
                            if _coconut.isinstance(_coconut_case_match_to_0, Failure):  #54 (line in Coconut source)
                                _coconut_match_temp_22 = _coconut_match_data_fields(_coconut_case_match_to_0, Failure, 'Failure', 1)  #54 (line in Coconut source)
                                if _coconut_match_temp_22 is not None:  #54 (line in Coconut source)
                                    _coconut_match_set_name_errors = _coconut_match_temp_22[0]  #54 (line in Coconut source)
                                    _coconut_case_match_check_0 = True  #54 (line in Coconut source)
                            if _coconut_case_match_check_0:  #54 (line in Coconut source)
                                errors = _coconut_match_set_name_errors  #54 (line in Coconut source)
                            if _coconut_case_match_check_0 is True:  #54 (line in Coconut source)
                                return Failure(T.cast(T.Any, [*errors, *w1]))  #54 (line in Coconut source)
                        if _coconut_case_match_check_0 is False:  #52 (line in Coconut source)
                            if TYPE_CHECKING:  #52 (line in Coconut source)
                                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #52 (line in Coconut source)
                                if _coconut.isinstance(_coconut_case_match_to_0, Success) or _coconut.isinstance(_coconut_case_match_to_0, Failure):  #52 (line in Coconut source)
                                    _coconut.match_already_handled()  #52 (line in Coconut source)
                                else:  #52 (line in Coconut source)
                                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #52 (line in Coconut source)
                                    _coconut.match_unhandled(_coconut_case_match_to_0)  #52 (line in Coconut source)

                        raise _coconut_MatchError('match asResult(func(x)):', _coconut_case_match_to_0)  #52 (line in Coconut source)


            if not _coconut_match_check_2:  #55 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #55 (line in Coconut source)
                if _coconut_match_args_len == 2:  #55 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_args[0]  #55 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_30, Failure):  #55 (line in Coconut source)
                        _coconut_match_temp_31 = _coconut_match_data_fields(_coconut_match_temp_30, Failure, 'Failure', 1)  #55 (line in Coconut source)
                        if _coconut_match_temp_31 is not None:  #55 (line in Coconut source)
                            _coconut_match_set_name_errors = _coconut_match_temp_31[0]  #55 (line in Coconut source)
                            if not _coconut_match_kwargs:  #55 (line in Coconut source)
                                _coconut_match_check_2 = True  #55 (line in Coconut source)
                if _coconut_match_check_2:  #55 (line in Coconut source)
                    errors = _coconut_match_set_name_errors  #55 (line in Coconut source)

                    return Failure(errors)  #55 (line in Coconut source)


            if _coconut_match_check_2 is False:  #48 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __bind__[E2, B]', _coconut_match_args, _coconut_match_kwargs)  #48 (line in Coconut source)




    if TYPE_CHECKING:  #57 (line in Coconut source)
        @_coconut_tco  #57 (line in Coconut source)
        def __catchError__(self: _coconut.typing.Union[Success[_coconut_typevar_E_0, _coconut_typevar_A_0], Failure[_coconut_typevar_E_0, _coconut_typevar_A_0]], handler: _coconut.typing.Callable[[_coconut_typevar_E_0], T.Any]) -> Result[T.Any, T.Any]:  # pyright: ignore[reportGeneralTypeIssues]  #57 (line in Coconut source)

            if _coconut.isinstance(self, Failure):  #59 (line in Coconut source)
                errors = self.errors  #59 (line in Coconut source)
                return asResult(handler(errors[0]))  #59 (line in Coconut source)
            found = self  #60 (line in Coconut source)
            return found  #60 (line in Coconut source)


    #: type GQLResult = Result GQLError
    else:  #57 (line in Coconut source)
        @_coconut_tco  #57 (line in Coconut source)
        @_coconut_match_params('1 self, handler', {"handler": '_coconut.typing.Callable[[_coconut_typevar_E_0], T.Any]', "return": 'Result[T.Any, T.Any]'}, classdict=_coconut.locals())  #57 (line in Coconut source)
        def __catchError__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #57 (line in Coconut source)

            _coconut_match_check_3 = False  # type: _coconut.bool  #57 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #57 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #57 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #57 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #57 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #57 (line in Coconut source)
            if not _coconut_match_check_3:  #59 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #59 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("handler" in _coconut_match_kwargs)):  #59 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_args[0]  #59 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("handler")  #59 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_32, Failure):  #59 (line in Coconut source)
                        _coconut_match_temp_34 = _coconut_match_data_fields(_coconut_match_temp_32, Failure, 'Failure', 1)  #59 (line in Coconut source)
                        _coconut_match_set_name_handler = _coconut_match_temp_33  #59 (line in Coconut source)
                        if _coconut_match_temp_34 is not None:  #59 (line in Coconut source)
                            _coconut_match_set_name_errors = _coconut_match_temp_34[0]  #59 (line in Coconut source)
                            if not _coconut_match_kwargs:  #59 (line in Coconut source)
                                _coconut_match_check_3 = True  #59 (line in Coconut source)
                if _coconut_match_check_3:  #59 (line in Coconut source)
                    errors = _coconut_match_set_name_errors  #59 (line in Coconut source)
                    handler = _coconut_match_set_name_handler  #59 (line in Coconut source)

                    return _coconut_tail_call_of(asResult)(handler(errors[0]))  #59 (line in Coconut source)

            if not _coconut_match_check_3:  #60 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #60 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("found" not in _coconut_match_kwargs):  #60 (line in Coconut source)
                    _coconut_match_set_name_found = _coconut_match_args[0]  #60 (line in Coconut source)
                    if not _coconut_match_kwargs:  #60 (line in Coconut source)
                        _coconut_match_check_3 = True  #60 (line in Coconut source)
                if _coconut_match_check_3:  #60 (line in Coconut source)
                    found = _coconut_match_set_name_found  #60 (line in Coconut source)

                    return found  #60 (line in Coconut source)




            if _coconut_match_check_3 is False:  #57 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __catchError__', _coconut_match_args, _coconut_match_kwargs)  #57 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #14 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Result = _coconut.class_named(_coconut_py_str('Result'))(_coconut_union_Result)  #14 (line in Coconut source)
if TYPE_CHECKING:  #21 (line in Coconut source)
    class _coconut_data_fields_Success(_coconut.typing.Tuple['_coconut_typevar_A_0', '_coconut.typing.Sequence[_coconut_typevar_E_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_E_0, _coconut_typevar_A_0]):  #21 (line in Coconut source)
        __match_args__ = ('result', 'warnings')  #21 (line in Coconut source)
        def __new__(cls, result: '_coconut_typevar_A_0', warnings: '_coconut.typing.Sequence[_coconut_typevar_E_0]'):  #21 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #21 (line in Coconut source)
        @_coconut.property  #21 (line in Coconut source)
        def result(self) -> '_coconut_typevar_A_0':  #21 (line in Coconut source)
            raise _coconut.NotImplementedError()  #21 (line in Coconut source)
        @_coconut.property  #21 (line in Coconut source)
        def warnings(self) -> '_coconut.typing.Sequence[_coconut_typevar_E_0]':  #21 (line in Coconut source)
            raise _coconut.NotImplementedError()  #21 (line in Coconut source)
else:  #21 (line in Coconut source)
    class _coconut_data_fields_Success(_coconut.NamedTuple("Success", [("result", '_coconut_typevar_A_0'), ("warnings", '_coconut.typing.Sequence[_coconut_typevar_E_0]')]), _coconut.typing.Generic[_coconut_typevar_E_0, _coconut_typevar_A_0]):  #21 (line in Coconut source)
        __slots__ = ()  #21 (line in Coconut source)
class Success(_coconut_union_Result[_coconut_typevar_E_0, _coconut_typevar_A_0], _coconut_data_fields_Success[_coconut_typevar_E_0, _coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #21 (line in Coconut source)
    __slots__ = ()  #21 (line in Coconut source)
    _coconut_is_data = True  #21 (line in Coconut source)
    __match_args__ = ('result', 'warnings')  #21 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #21 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #21 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #21 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #21 (line in Coconut source)
    def __eq__(self, other):  #21 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #21 (line in Coconut source)
    def __hash__(self):  #21 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #21 (line in Coconut source)
    if not TYPE_CHECKING:  #21 (line in Coconut source)
        result: _coconut_typevar_A_0  #21 (line in Coconut source)
        warnings: _coconut.typing.Sequence[_coconut_typevar_E_0]  #21 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #21 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #21 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #21 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #21 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #21 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #21 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (result, warnings,) = _coconut.data_field_getters(2)  #21 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #21 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #21 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #21 (line in Coconut source)
        __iter_getitem__ = None  #21 (line in Coconut source)
    def __new__(cls, result: _coconut_typevar_A_0, warnings: _coconut.typing.Sequence[_coconut_typevar_E_0]=()):  #21 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (result, warnings))  #21 (line in Coconut source)
    if not TYPE_CHECKING:  #21 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0]}  #21 (line in Coconut source)
        _field_defaults = {"warnings": __new__.__defaults__[0]}  #21 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('result', 'warnings'))  #21 (line in Coconut source)
if TYPE_CHECKING:  #22 (line in Coconut source)
    class _coconut_data_fields_Failure(_coconut.typing.Tuple['_coconut.typing.Sequence[_coconut_typevar_E_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_E_0, _coconut_typevar_A_0]):  #22 (line in Coconut source)
        __match_args__ = ('errors',)  #22 (line in Coconut source)
        def __new__(cls, errors: '_coconut.typing.Sequence[_coconut_typevar_E_0]') -> 'Failure[_coconut_typevar_E_0, _coconut.typing.Any]':  #22 (line in Coconut source)
            raise _coconut.NotImplementedError()  #22 (line in Coconut source)
        @_coconut.property  #22 (line in Coconut source)
        def errors(self) -> '_coconut.typing.Sequence[_coconut_typevar_E_0]':  #22 (line in Coconut source)
            raise _coconut.NotImplementedError()  #22 (line in Coconut source)
else:  #22 (line in Coconut source)
    class _coconut_data_fields_Failure(_coconut.NamedTuple("Failure", [("errors", '_coconut.typing.Sequence[_coconut_typevar_E_0]')]), _coconut.typing.Generic[_coconut_typevar_E_0, _coconut_typevar_A_0]):  #22 (line in Coconut source)
        __slots__ = ()  #22 (line in Coconut source)
class Failure(_coconut_union_Result[_coconut_typevar_E_0, _coconut_typevar_A_0], _coconut_data_fields_Failure[_coconut_typevar_E_0, _coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #22 (line in Coconut source)
    __slots__ = ()  #22 (line in Coconut source)
    _coconut_is_data = True  #22 (line in Coconut source)
    __match_args__ = ('errors',)  #22 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #22 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #22 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #22 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #22 (line in Coconut source)
    def __eq__(self, other):  #22 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #22 (line in Coconut source)
    def __hash__(self):  #22 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #22 (line in Coconut source)
    if not TYPE_CHECKING:  #22 (line in Coconut source)
        errors: _coconut.typing.Sequence[_coconut_typevar_E_0]  #22 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #22 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #22 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #22 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #22 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #22 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #22 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (errors,) = _coconut.data_field_getters(1)  #22 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #22 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #22 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #22 (line in Coconut source)
        __iter_getitem__ = None  #22 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('errors',))  #22 (line in Coconut source)

if TYPE_CHECKING:  #14 (line in Coconut source)
    Result: _coconut.typing.TypeAlias = _coconut.typing.Union[Success[_coconut_typevar_E_0, _coconut_typevar_A_0], Failure[_coconut_typevar_E_0, _coconut_typevar_A_0]]  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    _coconut_union_Result.__union_variants__ = (Success, Failure)  #14 (line in Coconut source)
    _coconut_union_Result.__union__ = _coconut_union_Result  #14 (line in Coconut source)
    Result = _coconut_union_Result  #14 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #64 (line in Coconut source)
if TYPE_CHECKING:  #64 (line in Coconut source)
    GQLResult = _coconut.TypeAliasType("GQLResult", 'Result[GQLError, _coconut_typevar_A_1]', type_params=(_coconut_typevar_A_1,))  # type: _coconut.typing.TypeAlias  #64 (line in Coconut source)
else:  #64 (line in Coconut source)
    GQLResult = _coconut_type_alias('GQLResult', 'Result[GQLError, _coconut_typevar_A_1]', _coconut.globals(), None, None, (_coconut_typevar_A_1,))  #64 (line in Coconut source)



@_coconut_tco  #67 (line in Coconut source)
def asResult(m: T.Any) -> T.Any:  #67 (line in Coconut source)
    """Resolves placeholders, such as pure(x), to a Result."""  #68 (line in Coconut source)
    return _coconut_tail_call_of((asTypeOf))(m, Success(None))  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asResult)  #67 (line in Coconut source)


def failed(err: _coconut.typing.Union[GQLError, str]) -> GQLResult[T.Any]:  #72 (line in Coconut source)
    """The one error."""  #73 (line in Coconut source)
    return Failure([asError(err),])  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(failed)  #72 (line in Coconut source)


def failedAll(errors: _coconut.typing.Sequence[GQLError]) -> GQLResult[T.Any]:  #77 (line in Coconut source)
    """
    throwErrors :: MonadError e m => NonEmpty e -> m b
    """  #80 (line in Coconut source)
    return Failure(errors)  #81 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(failedAll)  #77 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #84 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #84 (line in Coconut source)

@_coconut_tco  #88 (line in Coconut source)
def each(func: _coconut.typing.Callable[[_coconut_typevar_A_2], Result[T.Any, _coconut_typevar_B_3]], xs: _coconut.typing.Iterable[_coconut_typevar_A_2]) -> GQLResult[_coconut.typing.Sequence[_coconut_typevar_B_3]]:  #84 (line in Coconut source)
    """
    traverse, but without a do block or a stack: every x's result, or the
    errors of all of them.
    """  #88 (line in Coconut source)
    results = [asResult(func(x)) for x in xs]  #89 (line in Coconut source)
    errors = [err for r in results if (_coconut.isinstance)(r, Failure) for err in r.errors]  #90 (line in Coconut source)
    warnings = [w for r in results if (_coconut.isinstance)(r, Success) for w in r.warnings]  #91 (line in Coconut source)
    if errors:  #92 (line in Coconut source)
        return _coconut_tail_call_of(failedAll)([*errors, *warnings])  #93 (line in Coconut source)
    return Success([r.result for r in results], warnings)  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(each)  #84 (line in Coconut source)


_coconut_typevar_K_0 = _coconut.typing.TypeVar("_coconut_typevar_K_0", infer_variance=True)  #97 (line in Coconut source)
_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #97 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #97 (line in Coconut source)

@_coconut_tco  #101 (line in Coconut source)
def eachValue(  #97 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_A_3], Result[T.Any, _coconut_typevar_B_4]],  #98 (line in Coconut source)
    xs: T.Mapping[_coconut_typevar_K_0, _coconut_typevar_A_3]  #99 (line in Coconut source)
    ) -> GQLResult[T.Mapping[_coconut_typevar_K_0, _coconut_typevar_B_4]]:  #100 (line in Coconut source)
    """Each of a mapping's values."""  #101 (line in Coconut source)
    return _coconut_tail_call_of(each(func, xs.values()).__fmap__)(lambda ys: frozendict(zip(xs, ys)))  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(eachValue)  #97 (line in Coconut source)


if TYPE_CHECKING:  #105 (line in Coconut source)
    _coconut_typevar_E_1 = _coconut.typing.TypeVar("_coconut_typevar_E_1", infer_variance=True)  #105 (line in Coconut source)
    _coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #105 (line in Coconut source)
    _coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #105 (line in Coconut source)
    @_coconut_tco  #105 (line in Coconut source)
    def resultOr(on_errors: _coconut.typing.Callable[[_coconut.typing.Sequence[_coconut_typevar_E_1]], _coconut_typevar_B_5], on_success: _coconut.typing.Callable[[_coconut_typevar_A_4], _coconut_typevar_B_5], found: Result[_coconut_typevar_E_1, _coconut_typevar_A_4]) -> _coconut_typevar_B_5:  #105 (line in Coconut source)
        """
    resultOr :: (NonEmpty err -> b) -> (a -> b) -> Result err a -> b
    """  #105 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #105 (line in Coconut source)
            if _coconut.isinstance(found, Success) or _coconut.isinstance(found, Failure):  #105 (line in Coconut source)
                pass  #105 (line in Coconut source)
            else:  #105 (line in Coconut source)
                _coconut.match_must_be_total(found)  #105 (line in Coconut source)
        if _coconut.isinstance(found, Success):  #110 (line in Coconut source)
            x = found.result  #110 (line in Coconut source)
            return on_success(x)  #110 (line in Coconut source)
        if _coconut.isinstance(found, Failure):  #111 (line in Coconut source)
            errors = found.errors  #111 (line in Coconut source)
            return on_errors(errors)  #111 (line in Coconut source)


        raise _coconut.NotImplementedError  #105 (line in Coconut source)
else:  #105 (line in Coconut source)
    @_coconut_tco  #105 (line in Coconut source)
    @_coconut_match_params('3 on_errors, on_success, found')  #105 (line in Coconut source)
    def resultOr(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #105 (line in Coconut source)
        """
    resultOr :: (NonEmpty err -> b) -> (a -> b) -> Result err a -> b
    """  #105 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #105 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #105 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #105 (line in Coconut source)
        if not _coconut_match_check_4:  #110 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("on_success" not in _coconut_match_kwargs):  #110 (line in Coconut source)
                _coconut_match_set_name_on_success = _coconut_match_args[1]  #110 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[2]  #110 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_35, Success):  #110 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_data_fields(_coconut_match_temp_35, Success, 'Success', 2)  #110 (line in Coconut source)
                    if _coconut_match_temp_36 is not None:  #110 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_36[0]  #110 (line in Coconut source)
                        if not _coconut_match_kwargs:  #110 (line in Coconut source)
                            _coconut_match_check_4 = True  #110 (line in Coconut source)
            if _coconut_match_check_4:  #110 (line in Coconut source)
                on_success = _coconut_match_set_name_on_success  #110 (line in Coconut source)
                x = _coconut_match_set_name_x  #110 (line in Coconut source)

                return _coconut_tail_call_of(on_success)(x)  #110 (line in Coconut source)

        if not _coconut_match_check_4:  #111 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("on_errors" not in _coconut_match_kwargs):  #111 (line in Coconut source)
                _coconut_match_set_name_on_errors = _coconut_match_args[0]  #111 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[2]  #111 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_37, Failure):  #111 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_data_fields(_coconut_match_temp_37, Failure, 'Failure', 1)  #111 (line in Coconut source)
                    if _coconut_match_temp_38 is not None:  #111 (line in Coconut source)
                        _coconut_match_set_name_errors = _coconut_match_temp_38[0]  #111 (line in Coconut source)
                        if not _coconut_match_kwargs:  #111 (line in Coconut source)
                            _coconut_match_check_4 = True  #111 (line in Coconut source)
            if _coconut_match_check_4:  #111 (line in Coconut source)
                on_errors = _coconut_match_set_name_on_errors  #111 (line in Coconut source)
                errors = _coconut_match_set_name_errors  #111 (line in Coconut source)

                return _coconut_tail_call_of(on_errors)(errors)  #111 (line in Coconut source)



        if _coconut_match_check_4 is False:  #105 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def resultOr[E, A, B]', _coconut_match_args, _coconut_match_kwargs)  #105 (line in Coconut source)




_coconut_typevar_E_2 = _coconut.typing.TypeVar("_coconut_typevar_E_2", infer_variance=True)  #114 (line in Coconut source)
_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #114 (line in Coconut source)

@_coconut_tco  #117 (line in Coconut source)
def toEither(found: Result[_coconut_typevar_E_2, _coconut_typevar_A_5]) -> Either[_coconut.typing.Sequence[_coconut_typevar_E_2], _coconut_typevar_A_5]:  #114 (line in Coconut source)
    """
    toEither :: Result err b -> Either (NonEmpty err) b
    """  #117 (line in Coconut source)
    return _coconut_tail_call_of(resultOr)(Left, Right, found)  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toEither)  #114 (line in Coconut source)


if TYPE_CHECKING:  #121 (line in Coconut source)
    _coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #121 (line in Coconut source)
    @_coconut_tco  #121 (line in Coconut source)
    def sortErrors(found: GQLResult[_coconut_typevar_A_6]) -> GQLResult[_coconut_typevar_A_6]:  #121 (line in Coconut source)
        """
    sortErrors :: Result GQLError a -> Result GQLError a
    -- by where they are
    """  #121 (line in Coconut source)

        if _coconut.isinstance(found, Failure):  #127 (line in Coconut source)
            errors = found.errors  #127 (line in Coconut source)
            return failedAll(sorted(errors, key=((lambda _coconut_obj: _coconut_obj.sort_key()) if TYPE_CHECKING else _coconut.operator.methodcaller("sort_key"))))  #127 (line in Coconut source)
        return found  #128 (line in Coconut source)


else:  #121 (line in Coconut source)
    @_coconut_tco  #121 (line in Coconut source)
    @_coconut_match_params('0 found')  #121 (line in Coconut source)
    def sortErrors(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #121 (line in Coconut source)
        """
    sortErrors :: Result GQLError a -> Result GQLError a
    -- by where they are
    """  #121 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #121 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #121 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #121 (line in Coconut source)
        if not _coconut_match_check_5:  #127 (line in Coconut source)
            if _coconut_match_args_len == 1:  #127 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[0]  #127 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_39, Failure):  #127 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_data_fields(_coconut_match_temp_39, Failure, 'Failure', 1)  #127 (line in Coconut source)
                    if _coconut_match_temp_40 is not None:  #127 (line in Coconut source)
                        _coconut_match_set_name_errors = _coconut_match_temp_40[0]  #127 (line in Coconut source)
                        if not _coconut_match_kwargs:  #127 (line in Coconut source)
                            _coconut_match_check_5 = True  #127 (line in Coconut source)
            if _coconut_match_check_5:  #127 (line in Coconut source)
                errors = _coconut_match_set_name_errors  #127 (line in Coconut source)

                return _coconut_tail_call_of(failedAll)(sorted(errors, key=((lambda _coconut_obj: _coconut_obj.sort_key()) if TYPE_CHECKING else _coconut.operator.methodcaller("sort_key"))))  #127 (line in Coconut source)

        if not _coconut_match_check_5:  #128 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("found" in _coconut_match_kwargs)):  #128 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("found")  #128 (line in Coconut source)
                _coconut_match_set_name_found = _coconut_match_temp_41  #128 (line in Coconut source)
                if not _coconut_match_kwargs:  #128 (line in Coconut source)
                    _coconut_match_check_5 = True  #128 (line in Coconut source)
            if _coconut_match_check_5:  #128 (line in Coconut source)
                found = _coconut_match_set_name_found  #128 (line in Coconut source)

                return found  #128 (line in Coconut source)



        if _coconut_match_check_5 is False:  #121 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def sortErrors[A]', _coconut_match_args, _coconut_match_kwargs)  #121 (line in Coconut source)




__all__ = [  #131 (line in Coconut source)
    "asResult",  #132 (line in Coconut source)
    "each",  #133 (line in Coconut source)
    "eachValue",  #134 (line in Coconut source)
    "failed",  #135 (line in Coconut source)
    "failedAll",  #136 (line in Coconut source)
    "Failure",  #137 (line in Coconut source)
    "GQLResult",  #138 (line in Coconut source)
    "Result",  #139 (line in Coconut source)
    "resultOr",  #140 (line in Coconut source)
    "sortErrors",  #141 (line in Coconut source)
    "Success",  #142 (line in Coconut source)
    "toEither"]  #143 (line in Coconut source)
