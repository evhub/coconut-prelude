#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x1fba5832

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Algebra/Lattice/Dropped.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Algebra.Lattice.Dropped: a lattice with a new top over it.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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

from prelude.Algebra.Lattice import bottom  #7 (line in Coconut source)
from prelude.Algebra.Lattice import join  #7 (line in Coconut source)
from prelude.Algebra.Lattice import meet  #7 (line in Coconut source)
from prelude.Algebra.Lattice import top  #7 (line in Coconut source)
from prelude.Algebra.PartialOrd import leq  #8 (line in Coconut source)
from prelude.base.classes import Monadic  #9 (line in Coconut source)
from prelude.base.classes import asTypeOf  #9 (line in Coconut source)
from prelude.base.deriving import deriving  #10 (line in Coconut source)
from prelude.base.deriving import Foldable  #10 (line in Coconut source)
from prelude.base.deriving import Functor  #10 (line in Coconut source)
from prelude.base.deriving import Ord  #10 (line in Coconut source)
from prelude.base.deriving import Read  #10 (line in Coconut source)
from prelude.base.deriving import Traversable  #10 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #14 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #25 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #30 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #35 (line in Coconut source)
if TYPE_CHECKING: _coconut_union_type_Dropped: 'Dropped[_coconut.typing.Any]'  #14 (line in Coconut source)
@deriving(Ord, Read, Functor, Foldable, Traversable)  #13 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('Dropped'))  #14 (line in Coconut source)
class _coconut_union_Dropped(_coconut.union_base, Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #14 (line in Coconut source)
    """
    data Dropped a = Drop a | Top
    """  #17 (line in Coconut source)
    __slots__ = ()  #14 (line in Coconut source)
    if TYPE_CHECKING:  #14 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Dropped[_coconut.typing.Any]], ...]]'  #14 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Dropped[_coconut.typing.Any]]]'  #14 (line in Coconut source)
    else:  #14 (line in Coconut source)
        _coconut_union_variants = ('Drop', 'Top')  #14 (line in Coconut source)

    @staticmethod  #22 (line in Coconut source)
    def __pure__(x: T.Any) -> Dropped[T.Any]:  #23 (line in Coconut source)
        return Drop(x)  #23 (line in Coconut source)


    if TYPE_CHECKING:  #25 (line in Coconut source)
        @_coconut_tco  #25 (line in Coconut source)
        def __bind__(self: _coconut.typing.Union[Drop[_coconut_typevar_A_0], Top[_coconut_typevar_A_0]], func: _coconut.typing.Callable[[_coconut_typevar_A_0], Dropped[_coconut_typevar_B_0]]) -> Dropped[_coconut_typevar_B_0]:  # pyright: ignore[reportGeneralTypeIssues]  #25 (line in Coconut source)

            if _coconut.isinstance(self, Drop):  #27 (line in Coconut source)
                x = self.x  #27 (line in Coconut source)
                return func(x)  #27 (line in Coconut source)
            return self  # type: ignore  #28 (line in Coconut source)

    else:  #25 (line in Coconut source)
        @_coconut_tco  #25 (line in Coconut source)
        @_coconut_match_params('0 self, func')  #25 (line in Coconut source)
        def __bind__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #25 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #25 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #25 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #25 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #25 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #25 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #25 (line in Coconut source)
            if not _coconut_match_check_0:  #27 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #27 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #27 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #27 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #27 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, Drop):  #27 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_data_fields(_coconut_match_temp_0, Drop, 'Drop', 1)  #27 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_1  #27 (line in Coconut source)
                        if _coconut_match_temp_2 is not None:  #27 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_2[0]  #27 (line in Coconut source)
                            if not _coconut_match_kwargs:  #27 (line in Coconut source)
                                _coconut_match_check_0 = True  #27 (line in Coconut source)
                if _coconut_match_check_0:  #27 (line in Coconut source)
                    x = _coconut_match_set_name_x  #27 (line in Coconut source)
                    func = _coconut_match_set_name_func  #27 (line in Coconut source)

                    return _coconut_tail_call_of(func)(x)  #27 (line in Coconut source)

            if not _coconut_match_check_0:  # type: ignore  #28 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  # type: ignore  #28 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("self" not in _coconut_match_kwargs):  # type: ignore  #28 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_args[0]  # type: ignore  #28 (line in Coconut source)
                    if not _coconut_match_kwargs:  # type: ignore  #28 (line in Coconut source)
                        _coconut_match_check_0 = True  # type: ignore  #28 (line in Coconut source)
                if _coconut_match_check_0:  # type: ignore  #28 (line in Coconut source)
                    self = _coconut_match_set_name_self  # type: ignore  #28 (line in Coconut source)

                    return self  # type: ignore  #28 (line in Coconut source)


            if _coconut_match_check_0 is False:  #25 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __bind__[B]', _coconut_match_args, _coconut_match_kwargs)  #25 (line in Coconut source)




    if TYPE_CHECKING:  #30 (line in Coconut source)
        def __or__(self: _coconut.typing.Union[Drop[_coconut_typevar_A_0], Top[_coconut_typevar_A_0]], other: Dropped[_coconut_typevar_B_1]) -> Dropped[_coconut.Union[_coconut_typevar_A_0, _coconut_typevar_B_1]]:  # pyright: ignore[reportGeneralTypeIssues]  #30 (line in Coconut source)

            if _coconut.isinstance(self, Drop) and _coconut.isinstance(other, Drop):  #32 (line in Coconut source)
                x = self.x  #32 (line in Coconut source)
                y = other.x  #32 (line in Coconut source)
                return Drop(join(x, y))  #32 (line in Coconut source)
            return Top()  #33 (line in Coconut source)

    else:  #30 (line in Coconut source)
        @_coconut_match_params('2 self, other')  #30 (line in Coconut source)
        def __or__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #30 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #30 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #30 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #30 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #30 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #30 (line in Coconut source)
            if not _coconut_match_check_1:  #32 (line in Coconut source)
                if _coconut_match_args_len == 2:  #32 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0]  #32 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[1]  #32 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_3, Drop)) and (_coconut.isinstance(_coconut_match_temp_4, Drop)):  #32 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_data_fields(_coconut_match_temp_3, Drop, 'Drop', 1)  #32 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_data_fields(_coconut_match_temp_4, Drop, 'Drop', 1)  #32 (line in Coconut source)
                        if (_coconut_match_temp_5 is not None) and (_coconut_match_temp_6 is not None):  #32 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_5[0]  #32 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_6[0]  #32 (line in Coconut source)
                            if not _coconut_match_kwargs:  #32 (line in Coconut source)
                                _coconut_match_check_1 = True  #32 (line in Coconut source)
                if _coconut_match_check_1:  #32 (line in Coconut source)
                    x = _coconut_match_set_name_x  #32 (line in Coconut source)
                    y = _coconut_match_set_name_y  #32 (line in Coconut source)

                    return Drop(join(x, y))  #32 (line in Coconut source)

            if not _coconut_match_check_1:  #33 (line in Coconut source)
                if _coconut_match_args_len == 2:  #33 (line in Coconut source)
                    if not _coconut_match_kwargs:  #33 (line in Coconut source)
                        _coconut_match_check_1 = True  #33 (line in Coconut source)
                if _coconut_match_check_1:  #33 (line in Coconut source)

                    return Top()  #33 (line in Coconut source)


            if _coconut_match_check_1 is False:  #30 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __or__[B]', _coconut_match_args, _coconut_match_kwargs)  #30 (line in Coconut source)




    if TYPE_CHECKING:  #35 (line in Coconut source)
        def __and__(self: _coconut.typing.Union[Drop[_coconut_typevar_A_0], Top[_coconut_typevar_A_0]], other: Dropped[_coconut_typevar_B_2]) -> Dropped[_coconut.Union[_coconut_typevar_A_0, _coconut_typevar_B_2]]:  # pyright: ignore[reportGeneralTypeIssues]  #35 (line in Coconut source)

            if _coconut.isinstance(self, Drop) and _coconut.isinstance(other, Drop):  #37 (line in Coconut source)
                _coconut_case_x_0 = self.x  #37 (line in Coconut source)
                _coconut_case_y_0 = other.x  #37 (line in Coconut source)
                return Drop(meet(_coconut_case_x_0, _coconut_case_y_0))  #37 (line in Coconut source)
            if _coconut.isinstance(self, Top):  # type: ignore  #38 (line in Coconut source)
                _coconut_case_y_1 = other  # type: ignore  #38 (line in Coconut source)
                return _coconut_case_y_1  # type: ignore  #38 (line in Coconut source)
            _coconut_case_x_1 = self  # type: ignore  #39 (line in Coconut source)
            return _coconut_case_x_1  # type: ignore  #39 (line in Coconut source)

    else:  #35 (line in Coconut source)
        @_coconut_match_params('2 self, other')  #35 (line in Coconut source)
        def __and__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #35 (line in Coconut source)

            _coconut_match_check_2 = False  # type: _coconut.bool  #35 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #35 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #35 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #35 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #35 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #35 (line in Coconut source)
            if not _coconut_match_check_2:  #37 (line in Coconut source)
                if _coconut_match_args_len == 2:  #37 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[0]  #37 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[1]  #37 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_7, Drop)) and (_coconut.isinstance(_coconut_match_temp_8, Drop)):  #37 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_data_fields(_coconut_match_temp_7, Drop, 'Drop', 1)  #37 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_match_data_fields(_coconut_match_temp_8, Drop, 'Drop', 1)  #37 (line in Coconut source)
                        if (_coconut_match_temp_9 is not None) and (_coconut_match_temp_10 is not None):  #37 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_9[0]  #37 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_10[0]  #37 (line in Coconut source)
                            if not _coconut_match_kwargs:  #37 (line in Coconut source)
                                _coconut_match_check_2 = True  #37 (line in Coconut source)
                if _coconut_match_check_2:  #37 (line in Coconut source)
                    x = _coconut_match_set_name_x  #37 (line in Coconut source)
                    y = _coconut_match_set_name_y  #37 (line in Coconut source)

                    return Drop(meet(x, y))  #37 (line in Coconut source)

            if not _coconut_match_check_2:  # type: ignore  #38 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  # type: ignore  #38 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  # type: ignore  #38 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[0]  # type: ignore  #38 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  # type: ignore  #38 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_11, Top):  # type: ignore  #38 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_data_fields(_coconut_match_temp_11, Top, 'Top', 0)  # type: ignore  #38 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_12  # type: ignore  #38 (line in Coconut source)
                        if _coconut_match_temp_13 is not None:  # type: ignore  #38 (line in Coconut source)
                            if not _coconut_match_kwargs:  # type: ignore  #38 (line in Coconut source)
                                _coconut_match_check_2 = True  # type: ignore  #38 (line in Coconut source)
                if _coconut_match_check_2:  # type: ignore  #38 (line in Coconut source)
                    y = _coconut_match_set_name_y  # type: ignore  #38 (line in Coconut source)

                    return y  # type: ignore  #38 (line in Coconut source)

            if not _coconut_match_check_2:  # type: ignore  #39 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  # type: ignore  #39 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  # type: ignore  #39 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  # type: ignore  #39 (line in Coconut source)
                    if not _coconut_match_kwargs:  # type: ignore  #39 (line in Coconut source)
                        _coconut_match_check_2 = True  # type: ignore  #39 (line in Coconut source)
                if _coconut_match_check_2:  # type: ignore  #39 (line in Coconut source)
                    x = _coconut_match_set_name_x  # type: ignore  #39 (line in Coconut source)

                    return x  # type: ignore  #39 (line in Coconut source)


            if _coconut_match_check_2 is False:  #35 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __and__[B]', _coconut_match_args, _coconut_match_kwargs)  #35 (line in Coconut source)




    if TYPE_CHECKING:  #41 (line in Coconut source)
        def __bottom__(self: _coconut.typing.Union[Drop[_coconut_typevar_A_0], Top[_coconut_typevar_A_0]]) -> Dropped[_coconut_typevar_A_0]:  # pyright: ignore[reportGeneralTypeIssues]  #41 (line in Coconut source)

            if _coconut.isinstance(self, Drop):  #43 (line in Coconut source)
                x = self.x  #43 (line in Coconut source)
                return Drop((asTypeOf)(bottom, x))  #43 (line in Coconut source)
            return Drop(bottom)  #44 (line in Coconut source)

    else:  #41 (line in Coconut source)
        @_coconut_match_params('1 self', {"return": 'Dropped[_coconut_typevar_A_0]'}, classdict=_coconut.locals())  #41 (line in Coconut source)
        def __bottom__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #41 (line in Coconut source)

            _coconut_match_check_3 = False  # type: _coconut.bool  #41 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #41 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #41 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #41 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #41 (line in Coconut source)
            if not _coconut_match_check_3:  #43 (line in Coconut source)
                if _coconut_match_args_len == 1:  #43 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[0]  #43 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_14, Drop):  #43 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_data_fields(_coconut_match_temp_14, Drop, 'Drop', 1)  #43 (line in Coconut source)
                        if _coconut_match_temp_15 is not None:  #43 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_15[0]  #43 (line in Coconut source)
                            if not _coconut_match_kwargs:  #43 (line in Coconut source)
                                _coconut_match_check_3 = True  #43 (line in Coconut source)
                if _coconut_match_check_3:  #43 (line in Coconut source)
                    x = _coconut_match_set_name_x  #43 (line in Coconut source)

                    return Drop((asTypeOf)(bottom, x))  #43 (line in Coconut source)

            if not _coconut_match_check_3:  #44 (line in Coconut source)
                if _coconut_match_args_len == 1:  #44 (line in Coconut source)
                    if not _coconut_match_kwargs:  #44 (line in Coconut source)
                        _coconut_match_check_3 = True  #44 (line in Coconut source)
                if _coconut_match_check_3:  #44 (line in Coconut source)

                    return Drop(bottom)  #44 (line in Coconut source)


            if _coconut_match_check_3 is False:  #41 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __bottom__', _coconut_match_args, _coconut_match_kwargs)  #41 (line in Coconut source)




    @staticmethod  #46 (line in Coconut source)
    def __top__() -> Dropped[T.Any]:  #47 (line in Coconut source)
        return Top()  #47 (line in Coconut source)


    if TYPE_CHECKING:  #49 (line in Coconut source)
        @_coconut_tco  #49 (line in Coconut source)
        def __leq__(self: _coconut.typing.Union[Drop[_coconut_typevar_A_0], Top[_coconut_typevar_A_0]], other: Dropped[T.Any]) -> bool:  # pyright: ignore[reportGeneralTypeIssues]  #49 (line in Coconut source)

            _coconut_case_item_0 = other  #51 (line in Coconut source)
            if _coconut.isinstance(self, Drop) and _coconut.bool():  #51 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_0, Drop)  #51 (line in Coconut source)
                x = self.x  #51 (line in Coconut source)
                _coconut_case_y_2 = _coconut_case_item_0.x  #51 (line in Coconut source)
                return leq(x, _coconut_case_y_2)  #51 (line in Coconut source)
            _coconut_case_y_3 = other  #52 (line in Coconut source)
            return (_coconut.isinstance)(_coconut_case_y_3, Top)  #52 (line in Coconut source)


    else:  #49 (line in Coconut source)
        @_coconut_tco  #49 (line in Coconut source)
        @_coconut_match_params('2 self, other', {"other": 'Dropped[T.Any]', "return": 'bool'}, classdict=_coconut.locals())  #49 (line in Coconut source)
        def __leq__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #49 (line in Coconut source)

            _coconut_match_check_4 = False  # type: _coconut.bool  #49 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #49 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #49 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #49 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #49 (line in Coconut source)
            if not _coconut_match_check_4:  #51 (line in Coconut source)
                if _coconut_match_args_len == 2:  #51 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[0]  #51 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[1]  #51 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_16, Drop)) and (_coconut.isinstance(_coconut_match_temp_17, Drop)):  #51 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_data_fields(_coconut_match_temp_16, Drop, 'Drop', 1)  #51 (line in Coconut source)
                        _coconut_match_temp_19 = _coconut_match_data_fields(_coconut_match_temp_17, Drop, 'Drop', 1)  #51 (line in Coconut source)
                        if (_coconut_match_temp_18 is not None) and (_coconut_match_temp_19 is not None):  #51 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_18[0]  #51 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_19[0]  #51 (line in Coconut source)
                            if not _coconut_match_kwargs:  #51 (line in Coconut source)
                                _coconut_match_check_4 = True  #51 (line in Coconut source)
                if _coconut_match_check_4:  #51 (line in Coconut source)
                    x = _coconut_match_set_name_x  #51 (line in Coconut source)
                    y = _coconut_match_set_name_y  #51 (line in Coconut source)

                    return _coconut_tail_call_of(leq)(x, y)  #51 (line in Coconut source)

            if not _coconut_match_check_4:  #52 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #52 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #52 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_20  #52 (line in Coconut source)
                    if not _coconut_match_kwargs:  #52 (line in Coconut source)
                        _coconut_match_check_4 = True  #52 (line in Coconut source)
                if _coconut_match_check_4:  #52 (line in Coconut source)
                    y = _coconut_match_set_name_y  #52 (line in Coconut source)

                    return (_coconut.isinstance)(y, Top)  #52 (line in Coconut source)



            if _coconut_match_check_4 is False:  #49 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __leq__', _coconut_match_args, _coconut_match_kwargs)  #49 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #14 (line in Coconut source)
if TYPE_CHECKING:  #18 (line in Coconut source)
    class _coconut_data_fields_Drop(_coconut.typing.Tuple['_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #18 (line in Coconut source)
        __match_args__ = ('x',)  #18 (line in Coconut source)
        def __new__(cls, x: '_coconut_typevar_A_0'):  #18 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #18 (line in Coconut source)
        @_coconut.property  #18 (line in Coconut source)
        def x(self) -> '_coconut_typevar_A_0':  #18 (line in Coconut source)
            raise _coconut.NotImplementedError()  #18 (line in Coconut source)
else:  #18 (line in Coconut source)
    class _coconut_data_fields_Drop(_coconut.NamedTuple("Drop", [("x", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #18 (line in Coconut source)
        __slots__ = ()  #18 (line in Coconut source)
class Drop(_coconut_union_Dropped[_coconut_typevar_A_0], _coconut_data_fields_Drop[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #18 (line in Coconut source)
    __slots__ = ()  #18 (line in Coconut source)
    _coconut_is_data = True  #18 (line in Coconut source)
    __match_args__ = ('x',)  #18 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #18 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #18 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #18 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #18 (line in Coconut source)
    def __eq__(self, other):  #18 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #18 (line in Coconut source)
    def __hash__(self):  #18 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #18 (line in Coconut source)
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
class Top(_coconut_union_Dropped[_coconut_typevar_A_0], _coconut.collections.namedtuple("Top", ()), _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #19 (line in Coconut source)
    __slots__ = ()  #19 (line in Coconut source)
    _coconut_is_data = True  #19 (line in Coconut source)
    __match_args__ = ()  #19 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #19 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #19 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #19 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #19 (line in Coconut source)
    def __eq__(self, other):  #19 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #19 (line in Coconut source)
    def __hash__(self):  #19 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #19 (line in Coconut source)
    if not TYPE_CHECKING:  #19 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #19 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #19 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #19 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #19 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #19 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #19 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #19 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #19 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #19 (line in Coconut source)
        __iter_getitem__ = None  #19 (line in Coconut source)


if TYPE_CHECKING:  #14 (line in Coconut source)
    Dropped: _coconut.typing.TypeAlias = _coconut.typing.Union[Drop[_coconut_typevar_A_0], Top[_coconut_typevar_A_0]]  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    _coconut_union_Dropped.__union_variants__ = (Drop, Top)  #14 (line in Coconut source)
    _coconut_union_Dropped.__union__ = _coconut_union_Dropped  #14 (line in Coconut source)
    Dropped = _coconut_union_Dropped  #14 (line in Coconut source)

if TYPE_CHECKING:  #55 (line in Coconut source)
    _coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #55 (line in Coconut source)
    _coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #55 (line in Coconut source)
    @_coconut_tco  #55 (line in Coconut source)
    def foldDropped(z: _coconut_typevar_B_3, func: _coconut.typing.Callable[[_coconut_typevar_A_1], _coconut_typevar_B_3], x: Dropped[_coconut_typevar_A_1]) -> _coconut_typevar_B_3:  #55 (line in Coconut source)
        """
    foldDropped :: b -> (a -> b) -> Dropped a -> b
    """  #55 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #55 (line in Coconut source)
            if _coconut.isinstance(x, Top) or _coconut.isinstance(x, Drop):  #55 (line in Coconut source)
                pass  #55 (line in Coconut source)
            else:  #55 (line in Coconut source)
                _coconut.match_must_be_total(x)  #55 (line in Coconut source)
        if _coconut.isinstance(x, Top):  #60 (line in Coconut source)
            return z  #60 (line in Coconut source)
        if _coconut.isinstance(x, Drop):  #61 (line in Coconut source)
            _coconut_case_x_2 = x.x  #61 (line in Coconut source)
            return func(_coconut_case_x_2)  #61 (line in Coconut source)


        raise _coconut.NotImplementedError  #55 (line in Coconut source)
else:  #55 (line in Coconut source)
    @_coconut_tco  #55 (line in Coconut source)
    @_coconut_match_params('3 z, func, x')  #55 (line in Coconut source)
    def foldDropped(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #55 (line in Coconut source)
        """
    foldDropped :: b -> (a -> b) -> Dropped a -> b
    """  #55 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #55 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #55 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #55 (line in Coconut source)
        if not _coconut_match_check_5:  #60 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("z" not in _coconut_match_kwargs):  #60 (line in Coconut source)
                _coconut_match_set_name_z = _coconut_match_args[0]  #60 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[2]  #60 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_21, Top):  #60 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_data_fields(_coconut_match_temp_21, Top, 'Top', 0)  #60 (line in Coconut source)
                    if _coconut_match_temp_22 is not None:  #60 (line in Coconut source)
                        if not _coconut_match_kwargs:  #60 (line in Coconut source)
                            _coconut_match_check_5 = True  #60 (line in Coconut source)
            if _coconut_match_check_5:  #60 (line in Coconut source)
                z = _coconut_match_set_name_z  #60 (line in Coconut source)

                return z  #60 (line in Coconut source)

        if not _coconut_match_check_5:  #61 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("func" not in _coconut_match_kwargs):  #61 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[1]  #61 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[2]  #61 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_23, Drop):  #61 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_data_fields(_coconut_match_temp_23, Drop, 'Drop', 1)  #61 (line in Coconut source)
                    if _coconut_match_temp_24 is not None:  #61 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_24[0]  #61 (line in Coconut source)
                        if not _coconut_match_kwargs:  #61 (line in Coconut source)
                            _coconut_match_check_5 = True  #61 (line in Coconut source)
            if _coconut_match_check_5:  #61 (line in Coconut source)
                func = _coconut_match_set_name_func  #61 (line in Coconut source)
                x = _coconut_match_set_name_x  #61 (line in Coconut source)

                return _coconut_tail_call_of(func)(x)  #61 (line in Coconut source)



        if _coconut_match_check_5 is False:  #55 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def foldDropped[A, B]', _coconut_match_args, _coconut_match_kwargs)  #55 (line in Coconut source)




_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #64 (line in Coconut source)

@_coconut_tco  #67 (line in Coconut source)
def retractDropped(x: Dropped[_coconut_typevar_A_2]) -> _coconut_typevar_A_2:  #64 (line in Coconut source)
    """
    retractDropped :: BoundedMeetSemiLattice a => Dropped a -> a
    """  #67 (line in Coconut source)
    return _coconut_tail_call_of(foldDropped)(top, ident, x)  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(retractDropped)  #64 (line in Coconut source)


__all__ = [  #71 (line in Coconut source)
    "Dropped",  #72 (line in Coconut source)
    "foldDropped",  #73 (line in Coconut source)
    "retractDropped",  #74 (line in Coconut source)
    "Drop",  #75 (line in Coconut source)
    "Top"]  #76 (line in Coconut source)
