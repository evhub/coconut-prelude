#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x7ab7b95f

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Distribution/Types/Condition.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Distribution.Types.Condition: conditions with variables.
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

from prelude.base.classes import Monadic  #7 (line in Coconut source)
from prelude.base.deriving import Foldable  #8 (line in Coconut source)
from prelude.base.deriving import Traversable  #8 (line in Coconut source)
from prelude.base.deriving import deriving  #8 (line in Coconut source)
from prelude.base.types import Either  #9 (line in Coconut source)
from prelude.base.types import either  #9 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #13 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #27 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #32 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #34 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #42 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #48 (line in Coconut source)
if TYPE_CHECKING:  #13 (line in Coconut source)
    class _coconut_type_first_Condition(_coconut.type_first['Condition']): pass  # pyright: ignore[reportMissingTypeArgument]  #13 (line in Coconut source)
@deriving(Foldable, Traversable)  #12 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('Condition'))  #13 (line in Coconut source)
class _coconut_union_Condition(_coconut.union_base, Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #13 (line in Coconut source)
    """
    data Condition c = Var c | Lit Bool | CNot (Condition c)
        | COr (Condition c) (Condition c) | CAnd (Condition c) (Condition c)
        deriving (Eq, Show, Functor, Foldable, Traversable)
    """  #18 (line in Coconut source)

    __slots__ = ()  #13 (line in Coconut source)
    if TYPE_CHECKING:  #13 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Condition[_coconut.typing.Any]], ...]]'  #13 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Condition[_coconut.typing.Any]]]'  #13 (line in Coconut source)
    else:  #13 (line in Coconut source)
        _coconut_union_variants = ('Var', 'Lit', 'CNot', 'COr', 'CAnd')  #13 (line in Coconut source)

    @_coconut_tco  #27 (line in Coconut source)
    def __fmap__(self: _coconut.typing.Union[Var[_coconut_typevar_A_0], Lit[_coconut_typevar_A_0], CNot[_coconut_typevar_A_0], COr[_coconut_typevar_A_0], CAnd[_coconut_typevar_A_0]], func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> Condition[_coconut_typevar_B_0]:  # pyright: ignore[reportGeneralTypeIssues]  #27 (line in Coconut source)
        return _coconut_tail_call_of(self.__bind__)(  #27 (line in Coconut source)
            lambda x: Var(func(x)))  #28 (line in Coconut source)


    @staticmethod  #31 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_1) -> Condition[_coconut_typevar_B_1]:  #32 (line in Coconut source)
        return Var(x)  #32 (line in Coconut source)


    if TYPE_CHECKING:  #34 (line in Coconut source)
        @_coconut_tco  #34 (line in Coconut source)
        def __bind__(self: _coconut.typing.Union[Var[_coconut_typevar_A_0], Lit[_coconut_typevar_A_0], CNot[_coconut_typevar_A_0], COr[_coconut_typevar_A_0], CAnd[_coconut_typevar_A_0]], func: _coconut.typing.Callable[[_coconut_typevar_A_0], Condition[_coconut_typevar_B_2]]) -> Condition[_coconut_typevar_B_2]:  # pyright: ignore[reportGeneralTypeIssues]  #34 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #34 (line in Coconut source)
                if _coconut.isinstance(self, Var) or _coconut.isinstance(self, Lit) or _coconut.isinstance(self, CNot) or _coconut.isinstance(self, COr) or _coconut.isinstance(self, CAnd):  #34 (line in Coconut source)
                    pass  #34 (line in Coconut source)
                else:  #34 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #34 (line in Coconut source)
            if _coconut.isinstance(self, Var):  #36 (line in Coconut source)
                _coconut_case_x_0 = self.var  #36 (line in Coconut source)
                return func(_coconut_case_x_0)  #36 (line in Coconut source)
            if _coconut.isinstance(self, Lit):  #37 (line in Coconut source)
                _coconut_case_x_1 = self.value  #37 (line in Coconut source)
                return Lit(_coconut_case_x_1)  #37 (line in Coconut source)
            if _coconut.isinstance(self, CNot):  #38 (line in Coconut source)
                c = self.condition  #38 (line in Coconut source)
                return CNot(c.__bind__(func))  #38 (line in Coconut source)
            if _coconut.isinstance(self, COr):  #39 (line in Coconut source)
                _coconut_case_a_0 = self.left  #39 (line in Coconut source)
                _coconut_case_b_0 = self.right  #39 (line in Coconut source)
                return COr(_coconut_case_a_0.__bind__(func), _coconut_case_b_0.__bind__(func))  #39 (line in Coconut source)
            if _coconut.isinstance(self, CAnd):  #40 (line in Coconut source)
                _coconut_case_a_1 = self.left  #40 (line in Coconut source)
                _coconut_case_b_1 = self.right  #40 (line in Coconut source)
                return CAnd(_coconut_case_a_1.__bind__(func), _coconut_case_b_1.__bind__(func))  #40 (line in Coconut source)

            raise _coconut.NotImplementedError  #34 (line in Coconut source)
    else:  #34 (line in Coconut source)
        @_coconut_tco  #34 (line in Coconut source)
        @_coconut_match_params('1 self, func')  #34 (line in Coconut source)
        def __bind__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #34 (line in Coconut source)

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
                    if _coconut.isinstance(_coconut_match_temp_0, Var):  #36 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_data_fields(_coconut_match_temp_0, Var, 'Var', 1)  #36 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_1  #36 (line in Coconut source)
                        if _coconut_match_temp_2 is not None:  #36 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_2[0]  #36 (line in Coconut source)
                            if not _coconut_match_kwargs:  #36 (line in Coconut source)
                                _coconut_match_check_0 = True  #36 (line in Coconut source)
                if _coconut_match_check_0:  #36 (line in Coconut source)
                    x = _coconut_match_set_name_x  #36 (line in Coconut source)
                    func = _coconut_match_set_name_func  #36 (line in Coconut source)

                    return _coconut_tail_call_of(func)(x)  #36 (line in Coconut source)

            if not _coconut_match_check_0:  #37 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #37 (line in Coconut source)
                if _coconut_match_args_len == 2:  #37 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0]  #37 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_3, Lit):  #37 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_data_fields(_coconut_match_temp_3, Lit, 'Lit', 1)  #37 (line in Coconut source)
                        if _coconut_match_temp_4 is not None:  #37 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_4[0]  #37 (line in Coconut source)
                            if not _coconut_match_kwargs:  #37 (line in Coconut source)
                                _coconut_match_check_0 = True  #37 (line in Coconut source)
                if _coconut_match_check_0:  #37 (line in Coconut source)
                    x = _coconut_match_set_name_x  #37 (line in Coconut source)

                    return Lit(x)  #37 (line in Coconut source)

            if not _coconut_match_check_0:  #38 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #38 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #38 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[0]  #38 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #38 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_5, CNot):  #38 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_data_fields(_coconut_match_temp_5, CNot, 'CNot', 1)  #38 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_6  #38 (line in Coconut source)
                        if _coconut_match_temp_7 is not None:  #38 (line in Coconut source)
                            _coconut_match_set_name_c = _coconut_match_temp_7[0]  #38 (line in Coconut source)
                            if not _coconut_match_kwargs:  #38 (line in Coconut source)
                                _coconut_match_check_0 = True  #38 (line in Coconut source)
                if _coconut_match_check_0:  #38 (line in Coconut source)
                    c = _coconut_match_set_name_c  #38 (line in Coconut source)
                    func = _coconut_match_set_name_func  #38 (line in Coconut source)

                    return CNot(c.__bind__(func))  #38 (line in Coconut source)

            if not _coconut_match_check_0:  #39 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #39 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #39 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0]  #39 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #39 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_8, COr):  #39 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_match_data_fields(_coconut_match_temp_8, COr, 'COr', 2)  #39 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_9  #39 (line in Coconut source)
                        if _coconut_match_temp_10 is not None:  #39 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_10[0]  #39 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_10[1]  #39 (line in Coconut source)
                            if not _coconut_match_kwargs:  #39 (line in Coconut source)
                                _coconut_match_check_0 = True  #39 (line in Coconut source)
                if _coconut_match_check_0:  #39 (line in Coconut source)
                    a = _coconut_match_set_name_a  #39 (line in Coconut source)
                    b = _coconut_match_set_name_b  #39 (line in Coconut source)
                    func = _coconut_match_set_name_func  #39 (line in Coconut source)

                    return COr(a.__bind__(func), b.__bind__(func))  #39 (line in Coconut source)

            if not _coconut_match_check_0:  #40 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #40 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #40 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[0]  #40 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #40 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_11, CAnd):  #40 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_data_fields(_coconut_match_temp_11, CAnd, 'CAnd', 2)  #40 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_12  #40 (line in Coconut source)
                        if _coconut_match_temp_13 is not None:  #40 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_13[0]  #40 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_13[1]  #40 (line in Coconut source)
                            if not _coconut_match_kwargs:  #40 (line in Coconut source)
                                _coconut_match_check_0 = True  #40 (line in Coconut source)
                if _coconut_match_check_0:  #40 (line in Coconut source)
                    a = _coconut_match_set_name_a  #40 (line in Coconut source)
                    b = _coconut_match_set_name_b  #40 (line in Coconut source)
                    func = _coconut_match_set_name_func  #40 (line in Coconut source)

                    return CAnd(a.__bind__(func), b.__bind__(func))  #40 (line in Coconut source)


            if _coconut_match_check_0 is False:  #34 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __bind__[B]', _coconut_match_args, _coconut_match_kwargs)  #34 (line in Coconut source)




    def __mappend__(self: _coconut.typing.Union[Var[_coconut_typevar_A_0], Lit[_coconut_typevar_A_0], CNot[_coconut_typevar_A_0], COr[_coconut_typevar_A_0], CAnd[_coconut_typevar_A_0]], other: Condition[_coconut_typevar_B_3]) -> Condition[_coconut.Union[_coconut_typevar_A_0, _coconut_typevar_B_3]]:  # pyright: ignore[reportGeneralTypeIssues]  #42 (line in Coconut source)
        return COr(T.cast(T.Any, self), other)  #43 (line in Coconut source)


    @staticmethod  #45 (line in Coconut source)
    def __mempty__() -> Condition[T.Any]:  #46 (line in Coconut source)
        return Lit(False)  #46 (line in Coconut source)


    @_coconut_tco  #48 (line in Coconut source)
    def __alt__(self: _coconut.typing.Union[Var[_coconut_typevar_A_0], Lit[_coconut_typevar_A_0], CNot[_coconut_typevar_A_0], COr[_coconut_typevar_A_0], CAnd[_coconut_typevar_A_0]], other: Condition[_coconut_typevar_B_4]) -> Condition[_coconut.Union[_coconut_typevar_A_0, _coconut_typevar_B_4]]:  # pyright: ignore[reportGeneralTypeIssues]  #48 (line in Coconut source)
        return _coconut_tail_call_of(self.__mappend__)(other)  #49 (line in Coconut source)


    @staticmethod  #51 (line in Coconut source)
    def __empty__() -> Condition[T.Any]:  #52 (line in Coconut source)
        return Lit(False)  #52 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #13 (line in Coconut source)
if TYPE_CHECKING:  #20 (line in Coconut source)
    class _coconut_data_tuple_Var(_coconut.typing.Tuple['_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #20 (line in Coconut source)
        pass  #20 (line in Coconut source)
    class _coconut_data_fields_Var(_coconut_type_first_Condition, _coconut_data_tuple_Var[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #20 (line in Coconut source)
        __match_args__ = ('var',)  #20 (line in Coconut source)
        def __new__(cls, var: '_coconut_typevar_A_0'):  #20 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #20 (line in Coconut source)
        @_coconut.property  #20 (line in Coconut source)
        def var(self) -> '_coconut_typevar_A_0':  #20 (line in Coconut source)
            raise _coconut.NotImplementedError()  #20 (line in Coconut source)
else:  #20 (line in Coconut source)
    class _coconut_data_fields_Var(_coconut.NamedTuple("Var", [("var", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #20 (line in Coconut source)
        __slots__ = ()  #20 (line in Coconut source)
class Var(_coconut_union_Condition[_coconut_typevar_A_0], _coconut_data_fields_Var[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #20 (line in Coconut source)
    __slots__ = ()  #20 (line in Coconut source)
    _coconut_is_data = True  #20 (line in Coconut source)
    __match_args__ = ('var',)  #20 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #20 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #20 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #20 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #20 (line in Coconut source)
    def __eq__(self, other):  #20 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #20 (line in Coconut source)
    def __hash__(self):  #20 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #20 (line in Coconut source)
    if not TYPE_CHECKING:  #20 (line in Coconut source)
        var: _coconut_typevar_A_0  #20 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #20 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #20 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #20 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #20 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #20 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #20 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (var,) = _coconut.data_field_getters(1)  #20 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #20 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #20 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #20 (line in Coconut source)
        __iter_getitem__ = None  #20 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('var',))  #20 (line in Coconut source)
if TYPE_CHECKING:  #21 (line in Coconut source)
    class _coconut_data_tuple_Lit(_coconut.typing.Tuple['bool'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #21 (line in Coconut source)
        pass  #21 (line in Coconut source)
    class _coconut_data_fields_Lit(_coconut_type_first_Condition, _coconut_data_tuple_Lit[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #21 (line in Coconut source)
        __match_args__ = ('value',)  #21 (line in Coconut source)
        def __new__(cls, value: 'bool') -> 'Lit[_coconut.typing.Any]':  #21 (line in Coconut source)
            raise _coconut.NotImplementedError()  #21 (line in Coconut source)
        @_coconut.property  #21 (line in Coconut source)
        def value(self) -> 'bool':  #21 (line in Coconut source)
            raise _coconut.NotImplementedError()  #21 (line in Coconut source)
else:  #21 (line in Coconut source)
    class _coconut_data_fields_Lit(_coconut.NamedTuple("Lit", [("value", 'bool')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #21 (line in Coconut source)
        __slots__ = ()  #21 (line in Coconut source)
class Lit(_coconut_union_Condition[_coconut_typevar_A_0], _coconut_data_fields_Lit[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #21 (line in Coconut source)
    __slots__ = ()  #21 (line in Coconut source)
    _coconut_is_data = True  #21 (line in Coconut source)
    __match_args__ = ('value',)  #21 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #21 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #21 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #21 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #21 (line in Coconut source)
    def __eq__(self, other):  #21 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #21 (line in Coconut source)
    def __hash__(self):  #21 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #21 (line in Coconut source)
    if not TYPE_CHECKING:  #21 (line in Coconut source)
        value: bool  #21 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #21 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #21 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #21 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #21 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #21 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #21 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value,) = _coconut.data_field_getters(1)  #21 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #21 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #21 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #21 (line in Coconut source)
        __iter_getitem__ = None  #21 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value',))  #21 (line in Coconut source)
if TYPE_CHECKING:  #22 (line in Coconut source)
    class _coconut_data_tuple_CNot(_coconut.typing.Tuple[_coconut.typing.Union['Condition[_coconut_typevar_A_0]', '_coconut_never_type_Condition']], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #22 (line in Coconut source)
        pass  #22 (line in Coconut source)
    class _coconut_data_fields_CNot(_coconut_type_first_Condition, _coconut_data_tuple_CNot[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #22 (line in Coconut source)
        __match_args__ = ('condition',)  #22 (line in Coconut source)
        def __new__(cls, condition: 'Condition[_coconut_typevar_A_0]'):  #22 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #22 (line in Coconut source)
        @_coconut.property  #22 (line in Coconut source)
        def condition(self) -> 'Condition[_coconut_typevar_A_0]':  #22 (line in Coconut source)
            raise _coconut.NotImplementedError()  #22 (line in Coconut source)
else:  #22 (line in Coconut source)
    class _coconut_data_fields_CNot(_coconut.NamedTuple("CNot", [("condition", 'Condition[_coconut_typevar_A_0]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #22 (line in Coconut source)
        __slots__ = ()  #22 (line in Coconut source)
class CNot(_coconut_union_Condition[_coconut_typevar_A_0], _coconut_data_fields_CNot[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #22 (line in Coconut source)
    __slots__ = ()  #22 (line in Coconut source)
    _coconut_is_data = True  #22 (line in Coconut source)
    __match_args__ = ('condition',)  #22 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #22 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #22 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #22 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #22 (line in Coconut source)
    def __eq__(self, other):  #22 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #22 (line in Coconut source)
    def __hash__(self):  #22 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #22 (line in Coconut source)
    if not TYPE_CHECKING:  #22 (line in Coconut source)
        condition: Condition[_coconut_typevar_A_0]  #22 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #22 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #22 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #22 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #22 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #22 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #22 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (condition,) = _coconut.data_field_getters(1)  #22 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #22 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #22 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #22 (line in Coconut source)
        __iter_getitem__ = None  #22 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('condition',))  #22 (line in Coconut source)
if TYPE_CHECKING:  #23 (line in Coconut source)
    class _coconut_data_tuple_COr(_coconut.typing.Tuple[_coconut.typing.Union['Condition[_coconut_typevar_A_0]', '_coconut_never_type_Condition'], 'Condition[_coconut_typevar_A_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #23 (line in Coconut source)
        pass  #23 (line in Coconut source)
    class _coconut_data_fields_COr(_coconut_type_first_Condition, _coconut_data_tuple_COr[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #23 (line in Coconut source)
        __match_args__ = ('left', 'right')  #23 (line in Coconut source)
        def __new__(cls, left: 'Condition[_coconut_typevar_A_0]', right: 'Condition[_coconut_typevar_A_0]'):  #23 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #23 (line in Coconut source)
        @_coconut.property  #23 (line in Coconut source)
        def left(self) -> 'Condition[_coconut_typevar_A_0]':  #23 (line in Coconut source)
            raise _coconut.NotImplementedError()  #23 (line in Coconut source)
        @_coconut.property  #23 (line in Coconut source)
        def right(self) -> 'Condition[_coconut_typevar_A_0]':  #23 (line in Coconut source)
            raise _coconut.NotImplementedError()  #23 (line in Coconut source)
else:  #23 (line in Coconut source)
    class _coconut_data_fields_COr(_coconut.NamedTuple("COr", [("left", 'Condition[_coconut_typevar_A_0]'), ("right", 'Condition[_coconut_typevar_A_0]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #23 (line in Coconut source)
        __slots__ = ()  #23 (line in Coconut source)
class COr(_coconut_union_Condition[_coconut_typevar_A_0], _coconut_data_fields_COr[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #23 (line in Coconut source)
    __slots__ = ()  #23 (line in Coconut source)
    _coconut_is_data = True  #23 (line in Coconut source)
    __match_args__ = ('left', 'right')  #23 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #23 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #23 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #23 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #23 (line in Coconut source)
    def __eq__(self, other):  #23 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #23 (line in Coconut source)
    def __hash__(self):  #23 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #23 (line in Coconut source)
    if not TYPE_CHECKING:  #23 (line in Coconut source)
        left: Condition[_coconut_typevar_A_0]  #23 (line in Coconut source)
        right: Condition[_coconut_typevar_A_0]  #23 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #23 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #23 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #23 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #23 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #23 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #23 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (left, right,) = _coconut.data_field_getters(2)  #23 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #23 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #23 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #23 (line in Coconut source)
        __iter_getitem__ = None  #23 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('left', 'right'))  #23 (line in Coconut source)
if TYPE_CHECKING:  #24 (line in Coconut source)
    class _coconut_data_tuple_CAnd(_coconut.typing.Tuple[_coconut.typing.Union['Condition[_coconut_typevar_A_0]', '_coconut_never_type_Condition'], 'Condition[_coconut_typevar_A_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #24 (line in Coconut source)
        pass  #24 (line in Coconut source)
    class _coconut_data_fields_CAnd(_coconut_type_first_Condition, _coconut_data_tuple_CAnd[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #24 (line in Coconut source)
        __match_args__ = ('left', 'right')  #24 (line in Coconut source)
        def __new__(cls, left: 'Condition[_coconut_typevar_A_0]', right: 'Condition[_coconut_typevar_A_0]'):  #24 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #24 (line in Coconut source)
        @_coconut.property  #24 (line in Coconut source)
        def left(self) -> 'Condition[_coconut_typevar_A_0]':  #24 (line in Coconut source)
            raise _coconut.NotImplementedError()  #24 (line in Coconut source)
        @_coconut.property  #24 (line in Coconut source)
        def right(self) -> 'Condition[_coconut_typevar_A_0]':  #24 (line in Coconut source)
            raise _coconut.NotImplementedError()  #24 (line in Coconut source)
else:  #24 (line in Coconut source)
    class _coconut_data_fields_CAnd(_coconut.NamedTuple("CAnd", [("left", 'Condition[_coconut_typevar_A_0]'), ("right", 'Condition[_coconut_typevar_A_0]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #24 (line in Coconut source)
        __slots__ = ()  #24 (line in Coconut source)
class CAnd(_coconut_union_Condition[_coconut_typevar_A_0], _coconut_data_fields_CAnd[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #24 (line in Coconut source)
    __slots__ = ()  #24 (line in Coconut source)
    _coconut_is_data = True  #24 (line in Coconut source)
    __match_args__ = ('left', 'right')  #24 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #24 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #24 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #24 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #24 (line in Coconut source)
    def __eq__(self, other):  #24 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #24 (line in Coconut source)
    def __hash__(self):  #24 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #24 (line in Coconut source)
    if not TYPE_CHECKING:  #24 (line in Coconut source)
        left: Condition[_coconut_typevar_A_0]  #24 (line in Coconut source)
        right: Condition[_coconut_typevar_A_0]  #24 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #24 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #24 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #24 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #24 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #24 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #24 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (left, right,) = _coconut.data_field_getters(2)  #24 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #24 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #24 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #24 (line in Coconut source)
        __iter_getitem__ = None  #24 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('left', 'right'))  #24 (line in Coconut source)

if TYPE_CHECKING:  #13 (line in Coconut source)
    _coconut_never_type_Condition: _coconut.typing.TypeAlias = _coconut.Annotated[_coconut.typing.NoReturn, _coconut.type_first['_coconut.typing.Tuple[_coconut_data_tuple_Var[_coconut.typing.Any], _coconut_data_tuple_Lit[_coconut.typing.Any], _coconut_data_tuple_CNot[_coconut.typing.Any], _coconut_data_tuple_COr[_coconut.typing.Any], _coconut_data_tuple_CAnd[_coconut.typing.Any]]']]  # pyright: ignore[reportMissingTypeArgument]  #13 (line in Coconut source)
    Condition: _coconut.typing.TypeAlias = _coconut.typing.Union[_coconut_never_type_Condition, Var[_coconut_typevar_A_0], Lit[_coconut_typevar_A_0], CNot[_coconut_typevar_A_0], COr[_coconut_typevar_A_0], CAnd[_coconut_typevar_A_0]]  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    _coconut_union_Condition.__union_variants__ = (Var, Lit, CNot, COr, CAnd)  #13 (line in Coconut source)
    _coconut_union_Condition.__union__ = _coconut_union_Condition  #13 (line in Coconut source)
    Condition = _coconut_union_Condition  #13 (line in Coconut source)

if TYPE_CHECKING:  #55 (line in Coconut source)
    _coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #55 (line in Coconut source)
    def cNot(c: Condition[_coconut_typevar_A_1]) -> Condition[_coconut_typevar_A_1]:  #55 (line in Coconut source)
        """
    cNot :: Condition a -> Condition a
    -- the opposite, as simple as it can be
    """  #55 (line in Coconut source)


        if _coconut.isinstance(c, Lit):  #63 (line in Coconut source)
            x = c.value  #63 (line in Coconut source)
            return Lit(not x)  #63 (line in Coconut source)
        if _coconut.isinstance(c, CNot):  #64 (line in Coconut source)
            _coconut_case_c_0 = c.condition  #64 (line in Coconut source)
            return _coconut_case_c_0  #64 (line in Coconut source)
        return CNot(c)  #65 (line in Coconut source)


else:  #55 (line in Coconut source)
    @_coconut_match_params('0 c')  #55 (line in Coconut source)
    def cNot(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #55 (line in Coconut source)
        """
    cNot :: Condition a -> Condition a
    -- the opposite, as simple as it can be
    """  #55 (line in Coconut source)


        _coconut_match_check_1 = False  # type: _coconut.bool  #55 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #55 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #55 (line in Coconut source)
        if not _coconut_match_check_1:  #63 (line in Coconut source)
            if _coconut_match_args_len == 1:  #63 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0]  #63 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, Lit):  #63 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_data_fields(_coconut_match_temp_14, Lit, 'Lit', 1)  #63 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #63 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_15[0]  #63 (line in Coconut source)
                        if not _coconut_match_kwargs:  #63 (line in Coconut source)
                            _coconut_match_check_1 = True  #63 (line in Coconut source)
            if _coconut_match_check_1:  #63 (line in Coconut source)
                x = _coconut_match_set_name_x  #63 (line in Coconut source)

                return Lit(not x)  #63 (line in Coconut source)

        if not _coconut_match_check_1:  #64 (line in Coconut source)
            if _coconut_match_args_len == 1:  #64 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0]  #64 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, CNot):  #64 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_data_fields(_coconut_match_temp_16, CNot, 'CNot', 1)  #64 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #64 (line in Coconut source)
                        _coconut_match_set_name_c = _coconut_match_temp_17[0]  #64 (line in Coconut source)
                        if not _coconut_match_kwargs:  #64 (line in Coconut source)
                            _coconut_match_check_1 = True  #64 (line in Coconut source)
            if _coconut_match_check_1:  #64 (line in Coconut source)
                c = _coconut_match_set_name_c  #64 (line in Coconut source)

                return c  #64 (line in Coconut source)

        if not _coconut_match_check_1:  #65 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("c" in _coconut_match_kwargs)):  #65 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("c")  #65 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_match_temp_18  #65 (line in Coconut source)
                if not _coconut_match_kwargs:  #65 (line in Coconut source)
                    _coconut_match_check_1 = True  #65 (line in Coconut source)
            if _coconut_match_check_1:  #65 (line in Coconut source)
                c = _coconut_match_set_name_c  #65 (line in Coconut source)

                return CNot(c)  #65 (line in Coconut source)



        if _coconut_match_check_1 is False:  #55 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def cNot[A]', _coconut_match_args, _coconut_match_kwargs)  #55 (line in Coconut source)




if TYPE_CHECKING:  #68 (line in Coconut source)
    _coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #68 (line in Coconut source)
    def cAnd(a: Condition[_coconut_typevar_A_2], b: Condition[_coconut_typevar_A_2]) -> Condition[_coconut_typevar_A_2]:  #68 (line in Coconut source)
        """
    cAnd :: Condition a -> Condition a -> Condition a
    """  #68 (line in Coconut source)


        if _coconut.isinstance(a, Lit) and _coconut.isinstance(a.value, _coconut.bool) and a.value is False:  #75 (line in Coconut source)
            return Lit(False)  #75 (line in Coconut source)
        if _coconut.isinstance(b, Lit) and _coconut.isinstance(b.value, _coconut.bool) and b.value is False:  #76 (line in Coconut source)
            return Lit(False)  #76 (line in Coconut source)
        if _coconut.isinstance(a, Lit):  #77 (line in Coconut source)
            return b  #77 (line in Coconut source)
        if _coconut.isinstance(b, Lit):  #78 (line in Coconut source)
            return a  #78 (line in Coconut source)
        return CAnd(a, b)  #79 (line in Coconut source)


else:  #68 (line in Coconut source)
    @_coconut_match_params('0 a, b')  #68 (line in Coconut source)
    def cAnd(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #68 (line in Coconut source)
        """
    cAnd :: Condition a -> Condition a -> Condition a
    """  #68 (line in Coconut source)


        _coconut_match_check_2 = False  # type: _coconut.bool  #68 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #68 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #68 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #68 (line in Coconut source)
        if not _coconut_match_check_2:  #75 (line in Coconut source)
            if _coconut_match_args_len == 2:  #75 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0]  #75 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_19, Lit):  #75 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_data_fields(_coconut_match_temp_19, Lit, 'Lit', 1)  #75 (line in Coconut source)
                    if (_coconut_match_temp_20 is not None) and (_coconut_match_temp_20[0] == False):  #75 (line in Coconut source)
                        if not _coconut_match_kwargs:  #75 (line in Coconut source)
                            _coconut_match_check_2 = True  #75 (line in Coconut source)
            if _coconut_match_check_2:  #75 (line in Coconut source)

                return Lit(False)  #75 (line in Coconut source)

        if not _coconut_match_check_2:  #76 (line in Coconut source)
            if not TYPE_CHECKING:  #76 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[1], Lit)) if _coconut_match_args_len == 2 else False  #76 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #76 (line in Coconut source)
                if _coconut_match_args_len == 2:  #76 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[1]  #76 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_21, Lit)):  #76 (line in Coconut source)
                        _coconut_match_temp_22 = _coconut_match_data_fields(_coconut_match_temp_21, Lit, 'Lit', 1)  #76 (line in Coconut source)
                        if (_coconut_match_temp_22 is not None) and (_coconut_match_temp_22[0] == False):  #76 (line in Coconut source)
                            if not _coconut_match_kwargs:  #76 (line in Coconut source)
                                _coconut_match_check_2 = True  #76 (line in Coconut source)
                if _coconut_match_check_2:  #76 (line in Coconut source)

                    return Lit(False)  #76 (line in Coconut source)

        if not _coconut_match_check_2:  #77 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #77 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("b" in _coconut_match_kwargs)):  #77 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0]  #77 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("b")  #77 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_23, Lit):  #77 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_data_fields(_coconut_match_temp_23, Lit, 'Lit', 1)  #77 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_match_temp_24  #77 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #77 (line in Coconut source)
                        if not _coconut_match_kwargs:  #77 (line in Coconut source)
                            _coconut_match_check_2 = True  #77 (line in Coconut source)
            if _coconut_match_check_2:  #77 (line in Coconut source)
                b = _coconut_match_set_name_b  #77 (line in Coconut source)

                return b  #77 (line in Coconut source)

        if not _coconut_match_check_2:  #78 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #78 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #78 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("a" not in _coconut_match_kwargs):  #78 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_args[0]  #78 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_args[1]  #78 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_26, Lit)):  #78 (line in Coconut source)
                        _coconut_match_temp_27 = _coconut_match_data_fields(_coconut_match_temp_26, Lit, 'Lit', 1)  #78 (line in Coconut source)
                        if _coconut_match_temp_27 is not None:  #78 (line in Coconut source)
                            if not _coconut_match_kwargs:  #78 (line in Coconut source)
                                _coconut_match_check_2 = True  #78 (line in Coconut source)
                if _coconut_match_check_2:  #78 (line in Coconut source)
                    a = _coconut_match_set_name_a  #78 (line in Coconut source)

                    return a  #78 (line in Coconut source)

        if not _coconut_match_check_2:  #79 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #79 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("a" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("b" in _coconut_match_kwargs)):  #79 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("a")  #79 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("b")  #79 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_temp_28  #79 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_temp_29  #79 (line in Coconut source)
                if not _coconut_match_kwargs:  #79 (line in Coconut source)
                    _coconut_match_check_2 = True  #79 (line in Coconut source)
            if _coconut_match_check_2:  #79 (line in Coconut source)
                a = _coconut_match_set_name_a  #79 (line in Coconut source)
                b = _coconut_match_set_name_b  #79 (line in Coconut source)

                return CAnd(a, b)  #79 (line in Coconut source)



        if _coconut_match_check_2 is False:  #68 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def cAnd[A]', _coconut_match_args, _coconut_match_kwargs)  #68 (line in Coconut source)




if TYPE_CHECKING:  #82 (line in Coconut source)
    _coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #82 (line in Coconut source)
    def cOr(a: Condition[_coconut_typevar_A_3], b: Condition[_coconut_typevar_A_3]) -> Condition[_coconut_typevar_A_3]:  #82 (line in Coconut source)
        """
    cOr :: Eq v => Condition v -> Condition v -> Condition v
    """  #82 (line in Coconut source)


        if _coconut.isinstance(a, Lit) and _coconut.isinstance(a.value, _coconut.bool) and a.value is True:  #89 (line in Coconut source)
            return Lit(True)  #89 (line in Coconut source)
        if _coconut.isinstance(b, Lit) and _coconut.isinstance(b.value, _coconut.bool) and b.value is True:  #90 (line in Coconut source)
            return Lit(True)  #90 (line in Coconut source)
        if _coconut.isinstance(a, Lit):  #91 (line in Coconut source)
            return b  #91 (line in Coconut source)
        if _coconut.isinstance(b, Lit):  #92 (line in Coconut source)
            return a  #92 (line in Coconut source)
        if _coconut.isinstance(b, CNot):  #93 (line in Coconut source)
            _coconut_case_b_2 = b.condition  #93 (line in Coconut source)
            if a == _coconut_case_b_2:  #93 (line in Coconut source)
                return Lit(True)  #93 (line in Coconut source)
        if _coconut.isinstance(a, CNot):  #94 (line in Coconut source)
            _coconut_case_b_3 = _coconut_sentinel  #94 (line in Coconut source)
            _coconut_case_a_2 = a.condition  #94 (line in Coconut source)
            if _coconut_case_a_2 == _coconut_case_b_3:  #94 (line in Coconut source)
                return Lit(True)  #94 (line in Coconut source)
        return COr(a, b)  #95 (line in Coconut source)


else:  #82 (line in Coconut source)
    @_coconut_match_params('0 a, b')  #82 (line in Coconut source)
    def cOr(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #82 (line in Coconut source)
        """
    cOr :: Eq v => Condition v -> Condition v -> Condition v
    """  #82 (line in Coconut source)


        _coconut_match_check_3 = False  # type: _coconut.bool  #82 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #82 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #82 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #82 (line in Coconut source)
        if not _coconut_match_check_3:  #89 (line in Coconut source)
            if _coconut_match_args_len == 2:  #89 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0]  #89 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_30, Lit):  #89 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_data_fields(_coconut_match_temp_30, Lit, 'Lit', 1)  #89 (line in Coconut source)
                    if (_coconut_match_temp_31 is not None) and (_coconut_match_temp_31[0] == True):  #89 (line in Coconut source)
                        if not _coconut_match_kwargs:  #89 (line in Coconut source)
                            _coconut_match_check_3 = True  #89 (line in Coconut source)
            if _coconut_match_check_3:  #89 (line in Coconut source)

                return Lit(True)  #89 (line in Coconut source)

        if not _coconut_match_check_3:  #90 (line in Coconut source)
            if not TYPE_CHECKING:  #90 (line in Coconut source)
                _coconut_case_fact_1 = (_coconut.isinstance(_coconut_match_args[1], Lit)) if _coconut_match_args_len == 2 else False  #90 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #90 (line in Coconut source)
                if _coconut_match_args_len == 2:  #90 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_args[1]  #90 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_32, Lit)):  #90 (line in Coconut source)
                        _coconut_match_temp_33 = _coconut_match_data_fields(_coconut_match_temp_32, Lit, 'Lit', 1)  #90 (line in Coconut source)
                        if (_coconut_match_temp_33 is not None) and (_coconut_match_temp_33[0] == True):  #90 (line in Coconut source)
                            if not _coconut_match_kwargs:  #90 (line in Coconut source)
                                _coconut_match_check_3 = True  #90 (line in Coconut source)
                if _coconut_match_check_3:  #90 (line in Coconut source)

                    return Lit(True)  #90 (line in Coconut source)

        if not _coconut_match_check_3:  #91 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #91 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("b" in _coconut_match_kwargs)):  #91 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[0]  #91 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("b")  #91 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_34, Lit):  #91 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_data_fields(_coconut_match_temp_34, Lit, 'Lit', 1)  #91 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_match_temp_35  #91 (line in Coconut source)
                    if _coconut_match_temp_36 is not None:  #91 (line in Coconut source)
                        if not _coconut_match_kwargs:  #91 (line in Coconut source)
                            _coconut_match_check_3 = True  #91 (line in Coconut source)
            if _coconut_match_check_3:  #91 (line in Coconut source)
                b = _coconut_match_set_name_b  #91 (line in Coconut source)

                return b  #91 (line in Coconut source)

        if not _coconut_match_check_3:  #92 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #92 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #92 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("a" not in _coconut_match_kwargs):  #92 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_args[0]  #92 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_args[1]  #92 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_37, Lit)):  #92 (line in Coconut source)
                        _coconut_match_temp_38 = _coconut_match_data_fields(_coconut_match_temp_37, Lit, 'Lit', 1)  #92 (line in Coconut source)
                        if _coconut_match_temp_38 is not None:  #92 (line in Coconut source)
                            if not _coconut_match_kwargs:  #92 (line in Coconut source)
                                _coconut_match_check_3 = True  #92 (line in Coconut source)
                if _coconut_match_check_3:  #92 (line in Coconut source)
                    a = _coconut_match_set_name_a  #92 (line in Coconut source)

                    return a  #92 (line in Coconut source)

        if not _coconut_match_check_3:  #93 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #93 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("a" not in _coconut_match_kwargs):  #93 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_args[0]  #93 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[1]  #93 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_39, CNot):  #93 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_data_fields(_coconut_match_temp_39, CNot, 'CNot', 1)  #93 (line in Coconut source)
                    if _coconut_match_temp_40 is not None:  #93 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_40[0]  #93 (line in Coconut source)
                        if not _coconut_match_kwargs:  #93 (line in Coconut source)
                            _coconut_match_check_3 = True  #93 (line in Coconut source)
            if _coconut_match_check_3:  #93 (line in Coconut source)
                a = _coconut_match_set_name_a  #93 (line in Coconut source)
                b = _coconut_match_set_name_b  #93 (line in Coconut source)
                if a == b:  #93 (line in Coconut source)

                    return Lit(True)  #93 (line in Coconut source)
                else:  #93 (line in Coconut source)
                    _coconut_match_check_3 = False  #93 (line in Coconut source)

        if not _coconut_match_check_3:  #94 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #94 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("b" in _coconut_match_kwargs)):  #94 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[0]  #94 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("b")  #94 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_41, CNot):  #94 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_match_data_fields(_coconut_match_temp_41, CNot, 'CNot', 1)  #94 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_match_temp_42  #94 (line in Coconut source)
                    if _coconut_match_temp_43 is not None:  #94 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_43[0]  #94 (line in Coconut source)
                        if not _coconut_match_kwargs:  #94 (line in Coconut source)
                            _coconut_match_check_3 = True  #94 (line in Coconut source)
            if _coconut_match_check_3:  #94 (line in Coconut source)
                a = _coconut_match_set_name_a  #94 (line in Coconut source)
                b = _coconut_match_set_name_b  #94 (line in Coconut source)
                if a == b:  #94 (line in Coconut source)

                    return Lit(True)  #94 (line in Coconut source)
                else:  #94 (line in Coconut source)
                    _coconut_match_check_3 = False  #94 (line in Coconut source)

        if not _coconut_match_check_3:  #95 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #95 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("a" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("b" in _coconut_match_kwargs)):  #95 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("a")  #95 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("b")  #95 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_temp_44  #95 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_temp_45  #95 (line in Coconut source)
                if not _coconut_match_kwargs:  #95 (line in Coconut source)
                    _coconut_match_check_3 = True  #95 (line in Coconut source)
            if _coconut_match_check_3:  #95 (line in Coconut source)
                a = _coconut_match_set_name_a  #95 (line in Coconut source)
                b = _coconut_match_set_name_b  #95 (line in Coconut source)

                return COr(a, b)  #95 (line in Coconut source)



        if _coconut_match_check_3 is False:  #82 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def cOr[A]', _coconut_match_args, _coconut_match_kwargs)  #82 (line in Coconut source)




_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #98 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #98 (line in Coconut source)

def simplifyCondition(  #98 (line in Coconut source)
    condition: Condition[_coconut_typevar_A_4],  #99 (line in Coconut source)
    known: _coconut.typing.Callable[[_coconut_typevar_A_4], Either[_coconut_typevar_B_5, bool]]) -> (  #100 (line in Coconut source)
    _coconut.typing.Tuple[Condition[_coconut_typevar_B_5], _coconut.typing.Sequence[_coconut_typevar_B_5]]):  #101 (line in Coconut source)
    """
    simplifyCondition :: Condition c -> (c -> Either d Bool) -> (Condition d, [d])
    -- with what's known about the variables, and those that aren't known
    """  #105 (line in Coconut source)
    _coconut_where_simplified_0 = _simplified(condition, known)  #107 (line in Coconut source)


    return (_coconut_where_simplified_0, _variables(_coconut_where_simplified_0))  #106 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(simplifyCondition)  #98 (line in Coconut source)


if TYPE_CHECKING:  #110 (line in Coconut source)
    _coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #110 (line in Coconut source)
    _coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #110 (line in Coconut source)
    @_coconut_tco  #110 (line in Coconut source)
    def _simplified(condition: Condition[_coconut_typevar_A_5], known: _coconut.typing.Callable[[_coconut_typevar_A_5], Either[_coconut_typevar_B_6, bool]]) -> Condition[_coconut_typevar_B_6]:  #110 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #110 (line in Coconut source)
            if _coconut.isinstance(condition, Var) or _coconut.isinstance(condition, Lit) or _coconut.isinstance(condition, CNot) or _coconut.isinstance(condition, COr) or _coconut.isinstance(condition, CAnd):  #110 (line in Coconut source)
                pass  #110 (line in Coconut source)
            else:  #110 (line in Coconut source)
                _coconut.match_must_be_total(condition)  #110 (line in Coconut source)
        if _coconut.isinstance(condition, Var):  #112 (line in Coconut source)
            _coconut_case_x_2 = condition.var  #112 (line in Coconut source)
            return either(Var, Lit, known(_coconut_case_x_2))  #112 (line in Coconut source)
        if _coconut.isinstance(condition, Lit):  #113 (line in Coconut source)
            _coconut_case_x_3 = condition.value  #113 (line in Coconut source)
            return Lit(_coconut_case_x_3)  #113 (line in Coconut source)
        if _coconut.isinstance(condition, CNot):  #114 (line in Coconut source)
            c = condition.condition  #114 (line in Coconut source)
            return _negated(_simplified(c, known))  #114 (line in Coconut source)
        if _coconut.isinstance(condition, COr):  #115 (line in Coconut source)
            _coconut_case_a_3 = condition.left  #115 (line in Coconut source)
            _coconut_case_b_4 = condition.right  #115 (line in Coconut source)
            return _join(False, _simplified(_coconut_case_a_3, known), _simplified(_coconut_case_b_4, known))  #115 (line in Coconut source)
        if _coconut.isinstance(condition, CAnd):  #116 (line in Coconut source)
            _coconut_case_a_4 = condition.left  #116 (line in Coconut source)
            _coconut_case_b_5 = condition.right  #116 (line in Coconut source)
            return _join(True, _simplified(_coconut_case_a_4, known), _simplified(_coconut_case_b_5, known))  #116 (line in Coconut source)


        raise _coconut.NotImplementedError  #110 (line in Coconut source)
else:  #110 (line in Coconut source)
    @_coconut_tco  #110 (line in Coconut source)
    @_coconut_match_params('1 condition, known')  #110 (line in Coconut source)
    def _simplified(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #110 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #110 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #110 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #110 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #110 (line in Coconut source)
        if not _coconut_match_check_4:  #112 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #112 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("known" in _coconut_match_kwargs)):  #112 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[0]  #112 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("known")  #112 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_46, Var):  #112 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_data_fields(_coconut_match_temp_46, Var, 'Var', 1)  #112 (line in Coconut source)
                    _coconut_match_set_name_known = _coconut_match_temp_47  #112 (line in Coconut source)
                    if _coconut_match_temp_48 is not None:  #112 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_48[0]  #112 (line in Coconut source)
                        if not _coconut_match_kwargs:  #112 (line in Coconut source)
                            _coconut_match_check_4 = True  #112 (line in Coconut source)
            if _coconut_match_check_4:  #112 (line in Coconut source)
                x = _coconut_match_set_name_x  #112 (line in Coconut source)
                known = _coconut_match_set_name_known  #112 (line in Coconut source)

                return _coconut_tail_call_of(either)(Var, Lit, known(x))  #112 (line in Coconut source)

        if not _coconut_match_check_4:  #113 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #113 (line in Coconut source)
            if _coconut_match_args_len == 2:  #113 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[0]  #113 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_49, Lit):  #113 (line in Coconut source)
                    _coconut_match_temp_50 = _coconut_match_data_fields(_coconut_match_temp_49, Lit, 'Lit', 1)  #113 (line in Coconut source)
                    if _coconut_match_temp_50 is not None:  #113 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_50[0]  #113 (line in Coconut source)
                        if not _coconut_match_kwargs:  #113 (line in Coconut source)
                            _coconut_match_check_4 = True  #113 (line in Coconut source)
            if _coconut_match_check_4:  #113 (line in Coconut source)
                x = _coconut_match_set_name_x  #113 (line in Coconut source)

                return Lit(x)  #113 (line in Coconut source)

        if not _coconut_match_check_4:  #114 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #114 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("known" in _coconut_match_kwargs)):  #114 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[0]  #114 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("known")  #114 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_51, CNot):  #114 (line in Coconut source)
                    _coconut_match_temp_53 = _coconut_match_data_fields(_coconut_match_temp_51, CNot, 'CNot', 1)  #114 (line in Coconut source)
                    _coconut_match_set_name_known = _coconut_match_temp_52  #114 (line in Coconut source)
                    if _coconut_match_temp_53 is not None:  #114 (line in Coconut source)
                        _coconut_match_set_name_c = _coconut_match_temp_53[0]  #114 (line in Coconut source)
                        if not _coconut_match_kwargs:  #114 (line in Coconut source)
                            _coconut_match_check_4 = True  #114 (line in Coconut source)
            if _coconut_match_check_4:  #114 (line in Coconut source)
                c = _coconut_match_set_name_c  #114 (line in Coconut source)
                known = _coconut_match_set_name_known  #114 (line in Coconut source)

                return _coconut_tail_call_of(_negated)(_simplified(c, known))  #114 (line in Coconut source)

        if not _coconut_match_check_4:  #115 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #115 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("known" in _coconut_match_kwargs)):  #115 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[0]  #115 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("known")  #115 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_54, COr):  #115 (line in Coconut source)
                    _coconut_match_temp_56 = _coconut_match_data_fields(_coconut_match_temp_54, COr, 'COr', 2)  #115 (line in Coconut source)
                    _coconut_match_set_name_known = _coconut_match_temp_55  #115 (line in Coconut source)
                    if _coconut_match_temp_56 is not None:  #115 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_56[0]  #115 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_56[1]  #115 (line in Coconut source)
                        if not _coconut_match_kwargs:  #115 (line in Coconut source)
                            _coconut_match_check_4 = True  #115 (line in Coconut source)
            if _coconut_match_check_4:  #115 (line in Coconut source)
                a = _coconut_match_set_name_a  #115 (line in Coconut source)
                b = _coconut_match_set_name_b  #115 (line in Coconut source)
                known = _coconut_match_set_name_known  #115 (line in Coconut source)

                return _coconut_tail_call_of(_join)(False, _simplified(a, known), _simplified(b, known))  #115 (line in Coconut source)

        if not _coconut_match_check_4:  #116 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #116 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("known" in _coconut_match_kwargs)):  #116 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[0]  #116 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("known")  #116 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_57, CAnd):  #116 (line in Coconut source)
                    _coconut_match_temp_59 = _coconut_match_data_fields(_coconut_match_temp_57, CAnd, 'CAnd', 2)  #116 (line in Coconut source)
                    _coconut_match_set_name_known = _coconut_match_temp_58  #116 (line in Coconut source)
                    if _coconut_match_temp_59 is not None:  #116 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_59[0]  #116 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_59[1]  #116 (line in Coconut source)
                        if not _coconut_match_kwargs:  #116 (line in Coconut source)
                            _coconut_match_check_4 = True  #116 (line in Coconut source)
            if _coconut_match_check_4:  #116 (line in Coconut source)
                a = _coconut_match_set_name_a  #116 (line in Coconut source)
                b = _coconut_match_set_name_b  #116 (line in Coconut source)
                known = _coconut_match_set_name_known  #116 (line in Coconut source)

                return _coconut_tail_call_of(_join)(True, _simplified(a, known), _simplified(b, known))  #116 (line in Coconut source)



        if _coconut_match_check_4 is False:  #110 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _simplified[A, B]', _coconut_match_args, _coconut_match_kwargs)  #110 (line in Coconut source)




if TYPE_CHECKING:  #119 (line in Coconut source)
    _coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #119 (line in Coconut source)
    def _negated(condition: Condition[_coconut_typevar_A_6]) -> Condition[_coconut_typevar_A_6]:  #119 (line in Coconut source)

        if _coconut.isinstance(condition, Lit):  #121 (line in Coconut source)
            x = condition.value  #121 (line in Coconut source)
            return Lit(not x)  #121 (line in Coconut source)
        c = condition  #122 (line in Coconut source)
        return CNot(c)  #122 (line in Coconut source)


else:  #119 (line in Coconut source)
    @_coconut_match_params('1 condition')  #119 (line in Coconut source)
    def _negated(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #119 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #119 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #119 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #119 (line in Coconut source)
        if not _coconut_match_check_5:  #121 (line in Coconut source)
            if _coconut_match_args_len == 1:  #121 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[0]  #121 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_60, Lit):  #121 (line in Coconut source)
                    _coconut_match_temp_61 = _coconut_match_data_fields(_coconut_match_temp_60, Lit, 'Lit', 1)  #121 (line in Coconut source)
                    if _coconut_match_temp_61 is not None:  #121 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_61[0]  #121 (line in Coconut source)
                        if not _coconut_match_kwargs:  #121 (line in Coconut source)
                            _coconut_match_check_5 = True  #121 (line in Coconut source)
            if _coconut_match_check_5:  #121 (line in Coconut source)
                x = _coconut_match_set_name_x  #121 (line in Coconut source)

                return Lit(not x)  #121 (line in Coconut source)

        if not _coconut_match_check_5:  #122 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("c" in _coconut_match_kwargs)):  #122 (line in Coconut source)
                _coconut_match_temp_62 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("c")  #122 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_match_temp_62  #122 (line in Coconut source)
                if not _coconut_match_kwargs:  #122 (line in Coconut source)
                    _coconut_match_check_5 = True  #122 (line in Coconut source)
            if _coconut_match_check_5:  #122 (line in Coconut source)
                c = _coconut_match_set_name_c  #122 (line in Coconut source)

                return CNot(c)  #122 (line in Coconut source)



        if _coconut_match_check_5 is False:  #119 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _negated[A]', _coconut_match_args, _coconut_match_kwargs)  #119 (line in Coconut source)




if TYPE_CHECKING:  #125 (line in Coconut source)
    _coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #125 (line in Coconut source)
    def _join(unit: bool, a: Condition[_coconut_typevar_A_7], b: Condition[_coconut_typevar_A_7]) -> Condition[_coconut_typevar_A_7]:  #125 (line in Coconut source)

        if _coconut.isinstance(a, Lit):  #127 (line in Coconut source)
            _coconut_case_x_4 = a.value  #127 (line in Coconut source)
            return b if _coconut_case_x_4 == unit else Lit(_coconut_case_x_4)  #127 (line in Coconut source)
        if _coconut.isinstance(b, Lit):  #128 (line in Coconut source)
            _coconut_case_x_5 = b.value  #128 (line in Coconut source)
            return a if _coconut_case_x_5 == unit else Lit(_coconut_case_x_5)  #128 (line in Coconut source)
        if _coconut.isinstance(unit, _coconut.bool) and unit is True:  #129 (line in Coconut source)
            return CAnd(a, b)  #129 (line in Coconut source)
        return COr(a, b)  #130 (line in Coconut source)


else:  #125 (line in Coconut source)
    @_coconut_match_params('0 unit, a, b', {"unit": 'bool'})  #125 (line in Coconut source)
    def _join(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #125 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #125 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #125 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #125 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #125 (line in Coconut source)
        if not _coconut_match_check_6:  #127 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #127 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("unit" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("b" in _coconut_match_kwargs)):  #127 (line in Coconut source)
                _coconut_match_set_name_unit = _coconut_match_args[0]  #127 (line in Coconut source)
                _coconut_match_temp_63 = _coconut_match_args[1]  #127 (line in Coconut source)
                _coconut_match_temp_64 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("b")  #127 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_63, Lit):  #127 (line in Coconut source)
                    _coconut_match_temp_65 = _coconut_match_data_fields(_coconut_match_temp_63, Lit, 'Lit', 1)  #127 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_match_temp_64  #127 (line in Coconut source)
                    if _coconut_match_temp_65 is not None:  #127 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_65[0]  #127 (line in Coconut source)
                        if not _coconut_match_kwargs:  #127 (line in Coconut source)
                            _coconut_match_check_6 = True  #127 (line in Coconut source)
            if _coconut_match_check_6:  #127 (line in Coconut source)
                unit = _coconut_match_set_name_unit  #127 (line in Coconut source)
                x = _coconut_match_set_name_x  #127 (line in Coconut source)
                b = _coconut_match_set_name_b  #127 (line in Coconut source)

                return b if x == unit else Lit(x)  #127 (line in Coconut source)

        if not _coconut_match_check_6:  #128 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #128 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("unit" not in _coconut_match_kwargs) and ("a" not in _coconut_match_kwargs):  #128 (line in Coconut source)
                _coconut_match_set_name_unit = _coconut_match_args[0]  #128 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_args[1]  #128 (line in Coconut source)
                _coconut_match_temp_66 = _coconut_match_args[2]  #128 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_66, Lit):  #128 (line in Coconut source)
                    _coconut_match_temp_67 = _coconut_match_data_fields(_coconut_match_temp_66, Lit, 'Lit', 1)  #128 (line in Coconut source)
                    if _coconut_match_temp_67 is not None:  #128 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_67[0]  #128 (line in Coconut source)
                        if not _coconut_match_kwargs:  #128 (line in Coconut source)
                            _coconut_match_check_6 = True  #128 (line in Coconut source)
            if _coconut_match_check_6:  #128 (line in Coconut source)
                unit = _coconut_match_set_name_unit  #128 (line in Coconut source)
                a = _coconut_match_set_name_a  #128 (line in Coconut source)
                x = _coconut_match_set_name_x  #128 (line in Coconut source)

                return a if x == unit else Lit(x)  #128 (line in Coconut source)

        if not _coconut_match_check_6:  #129 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #129 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("a" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("b" in _coconut_match_kwargs)):  #129 (line in Coconut source)
                if _coconut_match_args[0] == True:  #129 (line in Coconut source)
                    _coconut_match_temp_68 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("a")  #129 (line in Coconut source)
                    _coconut_match_temp_69 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("b")  #129 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_temp_68  #129 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_match_temp_69  #129 (line in Coconut source)
                    if not _coconut_match_kwargs:  #129 (line in Coconut source)
                        _coconut_match_check_6 = True  #129 (line in Coconut source)
            if _coconut_match_check_6:  #129 (line in Coconut source)
                a = _coconut_match_set_name_a  #129 (line in Coconut source)
                b = _coconut_match_set_name_b  #129 (line in Coconut source)

                return CAnd(a, b)  #129 (line in Coconut source)

        if not _coconut_match_check_6:  #130 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #130 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("a" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("b" in _coconut_match_kwargs)):  #130 (line in Coconut source)
                _coconut_match_temp_70 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("a")  #130 (line in Coconut source)
                _coconut_match_temp_71 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("b")  #130 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_temp_70  #130 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_temp_71  #130 (line in Coconut source)
                if not _coconut_match_kwargs:  #130 (line in Coconut source)
                    _coconut_match_check_6 = True  #130 (line in Coconut source)
            if _coconut_match_check_6:  #130 (line in Coconut source)
                a = _coconut_match_set_name_a  #130 (line in Coconut source)
                b = _coconut_match_set_name_b  #130 (line in Coconut source)

                return COr(a, b)  #130 (line in Coconut source)



        if _coconut_match_check_6 is False:  #125 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _join[A]', _coconut_match_args, _coconut_match_kwargs)  #125 (line in Coconut source)




if TYPE_CHECKING:  #133 (line in Coconut source)
    _coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #133 (line in Coconut source)
    @_coconut_tco  #133 (line in Coconut source)
    def _variables(condition: Condition[_coconut_typevar_A_8]) -> _coconut.typing.Sequence[_coconut_typevar_A_8]:  #133 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #133 (line in Coconut source)
            if _coconut.isinstance(condition, Var) or _coconut.isinstance(condition, Lit) or _coconut.isinstance(condition, CNot) or _coconut.isinstance(condition, COr) or _coconut.isinstance(condition, CAnd):  #133 (line in Coconut source)
                pass  #133 (line in Coconut source)
            else:  #133 (line in Coconut source)
                _coconut.match_must_be_total(condition)  #133 (line in Coconut source)
        if _coconut.isinstance(condition, Var):  #135 (line in Coconut source)
            x = condition.var  #135 (line in Coconut source)
            return [x,]  #135 (line in Coconut source)
        if _coconut.isinstance(condition, Lit):  #136 (line in Coconut source)
            return []  #136 (line in Coconut source)
        if _coconut.isinstance(condition, CNot):  #137 (line in Coconut source)
            c = condition.condition  #137 (line in Coconut source)
            return _variables(c)  #137 (line in Coconut source)
        if _coconut.isinstance(condition, COr):  #138 (line in Coconut source)
            _coconut_case_a_5 = condition.left  #138 (line in Coconut source)
            _coconut_case_b_6 = condition.right  #138 (line in Coconut source)
            return [*_variables(_coconut_case_a_5), *_variables(_coconut_case_b_6)]  #138 (line in Coconut source)
        if _coconut.isinstance(condition, CAnd):  #139 (line in Coconut source)
            _coconut_case_a_6 = condition.left  #139 (line in Coconut source)
            _coconut_case_b_7 = condition.right  #139 (line in Coconut source)
            return [*_variables(_coconut_case_a_6), *_variables(_coconut_case_b_7)]  #139 (line in Coconut source)


        raise _coconut.NotImplementedError  #133 (line in Coconut source)
else:  #133 (line in Coconut source)
    @_coconut_tco  #133 (line in Coconut source)
    @_coconut_match_params('1 condition')  #133 (line in Coconut source)
    def _variables(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #133 (line in Coconut source)

        while True:  #133 (line in Coconut source)
            _coconut_match_check_7 = False  # type: _coconut.bool  #133 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #133 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #133 (line in Coconut source)
            if not _coconut_match_check_7:  #135 (line in Coconut source)
                if _coconut_match_args_len == 1:  #135 (line in Coconut source)
                    _coconut_match_temp_72 = _coconut_match_args[0]  #135 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_72, Var):  #135 (line in Coconut source)
                        _coconut_match_temp_73 = _coconut_match_data_fields(_coconut_match_temp_72, Var, 'Var', 1)  #135 (line in Coconut source)
                        if _coconut_match_temp_73 is not None:  #135 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_73[0]  #135 (line in Coconut source)
                            if not _coconut_match_kwargs:  #135 (line in Coconut source)
                                _coconut_match_check_7 = True  #135 (line in Coconut source)
                if _coconut_match_check_7:  #135 (line in Coconut source)
                    x = _coconut_match_set_name_x  #135 (line in Coconut source)

                    return [x,]  #135 (line in Coconut source)

            if not _coconut_match_check_7:  #136 (line in Coconut source)
                if _coconut_match_args_len == 1:  #136 (line in Coconut source)
                    _coconut_match_temp_74 = _coconut_match_args[0]  #136 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_74, Lit):  #136 (line in Coconut source)
                        _coconut_match_temp_75 = _coconut_match_data_fields(_coconut_match_temp_74, Lit, 'Lit', 1)  #136 (line in Coconut source)
                        if _coconut_match_temp_75 is not None:  #136 (line in Coconut source)
                            if not _coconut_match_kwargs:  #136 (line in Coconut source)
                                _coconut_match_check_7 = True  #136 (line in Coconut source)
                if _coconut_match_check_7:  #136 (line in Coconut source)

                    return []  #136 (line in Coconut source)

            if not _coconut_match_check_7:  #137 (line in Coconut source)
                if _coconut_match_args_len == 1:  #137 (line in Coconut source)
                    _coconut_match_temp_76 = _coconut_match_args[0]  #137 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_76, CNot):  #137 (line in Coconut source)
                        _coconut_match_temp_77 = _coconut_match_data_fields(_coconut_match_temp_76, CNot, 'CNot', 1)  #137 (line in Coconut source)
                        if _coconut_match_temp_77 is not None:  #137 (line in Coconut source)
                            _coconut_match_set_name_c = _coconut_match_temp_77[0]  #137 (line in Coconut source)
                            if not _coconut_match_kwargs:  #137 (line in Coconut source)
                                _coconut_match_check_7 = True  #137 (line in Coconut source)
                if _coconut_match_check_7:  #137 (line in Coconut source)
                    c = _coconut_match_set_name_c  #137 (line in Coconut source)

                    try:  #137 (line in Coconut source)
                        _coconut_tre_check_0 = _variables is _coconut_recursive_func_0  #137 (line in Coconut source)
                    except _coconut.NameError:  #137 (line in Coconut source)
                        _coconut_tre_check_0 = False  #137 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #137 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (c,), {}  #137 (line in Coconut source)
                        continue  #137 (line in Coconut source)
                    else:  #137 (line in Coconut source)
                        return _coconut_tail_call_of(_variables)(c)  #137 (line in Coconut source)


            if not _coconut_match_check_7:  #138 (line in Coconut source)
                if _coconut_match_args_len == 1:  #138 (line in Coconut source)
                    _coconut_match_temp_78 = _coconut_match_args[0]  #138 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_78, COr):  #138 (line in Coconut source)
                        _coconut_match_temp_79 = _coconut_match_data_fields(_coconut_match_temp_78, COr, 'COr', 2)  #138 (line in Coconut source)
                        if _coconut_match_temp_79 is not None:  #138 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_79[0]  #138 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_79[1]  #138 (line in Coconut source)
                            if not _coconut_match_kwargs:  #138 (line in Coconut source)
                                _coconut_match_check_7 = True  #138 (line in Coconut source)
                if _coconut_match_check_7:  #138 (line in Coconut source)
                    a = _coconut_match_set_name_a  #138 (line in Coconut source)
                    b = _coconut_match_set_name_b  #138 (line in Coconut source)

                    return [*_variables(a), *_variables(b)]  #138 (line in Coconut source)

            if not _coconut_match_check_7:  #139 (line in Coconut source)
                if _coconut_match_args_len == 1:  #139 (line in Coconut source)
                    _coconut_match_temp_80 = _coconut_match_args[0]  #139 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_80, CAnd):  #139 (line in Coconut source)
                        _coconut_match_temp_81 = _coconut_match_data_fields(_coconut_match_temp_80, CAnd, 'CAnd', 2)  #139 (line in Coconut source)
                        if _coconut_match_temp_81 is not None:  #139 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_81[0]  #139 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_81[1]  #139 (line in Coconut source)
                            if not _coconut_match_kwargs:  #139 (line in Coconut source)
                                _coconut_match_check_7 = True  #139 (line in Coconut source)
                if _coconut_match_check_7:  #139 (line in Coconut source)
                    a = _coconut_match_set_name_a  #139 (line in Coconut source)
                    b = _coconut_match_set_name_b  #139 (line in Coconut source)

                    return [*_variables(a), *_variables(b)]  #139 (line in Coconut source)



            if _coconut_match_check_7 is False:  #133 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _variables[A]', _coconut_match_args, _coconut_match_kwargs)  #133 (line in Coconut source)
            return None  #133 (line in Coconut source)

    _coconut_recursive_func_0 = _variables  #133 (line in Coconut source)



__all__ = [  #142 (line in Coconut source)
    "cAnd",  #143 (line in Coconut source)
    "CAnd",  #144 (line in Coconut source)
    "CNot",  #145 (line in Coconut source)
    "cNot",  #146 (line in Coconut source)
    "Condition",  #147 (line in Coconut source)
    "cOr",  #148 (line in Coconut source)
    "COr",  #149 (line in Coconut source)
    "Lit",  #150 (line in Coconut source)
    "simplifyCondition",  #151 (line in Coconut source)
    "Var"]  #152 (line in Coconut source)
