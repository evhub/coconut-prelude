#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x7bac1464

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Algebra/Lattice/Levitated.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Algebra.Lattice.Levitated: a lattice with a new bottom under it and a new
top over it.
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.Algebra.Lattice import bottom  #8 (line in Coconut source)
from prelude.Algebra.Lattice import join  #8 (line in Coconut source)
from prelude.Algebra.Lattice import meet  #8 (line in Coconut source)
from prelude.Algebra.Lattice import top  #8 (line in Coconut source)
from prelude.Algebra.PartialOrd import leq  #9 (line in Coconut source)
from prelude.base.classes import Monadic  #10 (line in Coconut source)
from prelude.base.deriving import deriving  #11 (line in Coconut source)
from prelude.base.deriving import Foldable  #11 (line in Coconut source)
from prelude.base.deriving import Functor  #11 (line in Coconut source)
from prelude.base.deriving import Ord  #11 (line in Coconut source)
from prelude.base.deriving import Read  #11 (line in Coconut source)
from prelude.base.deriving import Traversable  #11 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #15 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #27 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #32 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #39 (line in Coconut source)
if TYPE_CHECKING: _coconut_union_type_Levitated: 'Levitated[_coconut.typing.Any]'  #15 (line in Coconut source)
@deriving(Ord, Read, Functor, Foldable, Traversable)  #14 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('Levitated'))  #15 (line in Coconut source)
class _coconut_union_Levitated(_coconut.union_base, Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #15 (line in Coconut source)
    """
    data Levitated a = Bottom | Levitate a | Top
    """  #18 (line in Coconut source)
    __slots__ = ()  #15 (line in Coconut source)
    if TYPE_CHECKING:  #15 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Levitated[_coconut.typing.Any]], ...]]'  #15 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Levitated[_coconut.typing.Any]]]'  #15 (line in Coconut source)
    else:  #15 (line in Coconut source)
        _coconut_union_variants = ('Bottom', 'Levitate', 'Top')  #15 (line in Coconut source)

    @staticmethod  #24 (line in Coconut source)
    def __pure__(x: T.Any) -> Levitated[T.Any]:  #25 (line in Coconut source)
        return Levitate(x)  #25 (line in Coconut source)


    if TYPE_CHECKING:  #27 (line in Coconut source)
        @_coconut_tco  #27 (line in Coconut source)
        def __bind__(self: _coconut.typing.Union[Bottom[_coconut_typevar_A_0], Levitate[_coconut_typevar_A_0], Top[_coconut_typevar_A_0]], func: _coconut.typing.Callable[[_coconut_typevar_A_0], Levitated[_coconut_typevar_B_0]]) -> Levitated[_coconut_typevar_B_0]:  # pyright: ignore[reportGeneralTypeIssues]  #27 (line in Coconut source)

            if _coconut.isinstance(self, Levitate):  #29 (line in Coconut source)
                x = self.x  #29 (line in Coconut source)
                return func(x)  #29 (line in Coconut source)
            return self  # type: ignore  #30 (line in Coconut source)

    else:  #27 (line in Coconut source)
        @_coconut_tco  #27 (line in Coconut source)
        @_coconut_match_params('0 self, func')  #27 (line in Coconut source)
        def __bind__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #27 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #27 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #27 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #27 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #27 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #27 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #27 (line in Coconut source)
            if not _coconut_match_check_0:  #29 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #29 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #29 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #29 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #29 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, Levitate):  #29 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_data_fields(_coconut_match_temp_0, Levitate, 'Levitate', 1)  #29 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_1  #29 (line in Coconut source)
                        if _coconut_match_temp_2 is not None:  #29 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_2[0]  #29 (line in Coconut source)
                            if not _coconut_match_kwargs:  #29 (line in Coconut source)
                                _coconut_match_check_0 = True  #29 (line in Coconut source)
                if _coconut_match_check_0:  #29 (line in Coconut source)
                    x = _coconut_match_set_name_x  #29 (line in Coconut source)
                    func = _coconut_match_set_name_func  #29 (line in Coconut source)

                    return _coconut_tail_call_of(func)(x)  #29 (line in Coconut source)

            if not _coconut_match_check_0:  # type: ignore  #30 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  # type: ignore  #30 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("self" not in _coconut_match_kwargs):  # type: ignore  #30 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_args[0]  # type: ignore  #30 (line in Coconut source)
                    if not _coconut_match_kwargs:  # type: ignore  #30 (line in Coconut source)
                        _coconut_match_check_0 = True  # type: ignore  #30 (line in Coconut source)
                if _coconut_match_check_0:  # type: ignore  #30 (line in Coconut source)
                    self = _coconut_match_set_name_self  # type: ignore  #30 (line in Coconut source)

                    return self  # type: ignore  #30 (line in Coconut source)


            if _coconut_match_check_0 is False:  #27 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __bind__[B]', _coconut_match_args, _coconut_match_kwargs)  #27 (line in Coconut source)




    if TYPE_CHECKING:  #32 (line in Coconut source)
        def __or__(self: _coconut.typing.Union[Bottom[_coconut_typevar_A_0], Levitate[_coconut_typevar_A_0], Top[_coconut_typevar_A_0]], other: Levitated[_coconut_typevar_B_1]) -> Levitated[_coconut.Union[_coconut_typevar_A_0, _coconut_typevar_B_1]]:  # pyright: ignore[reportGeneralTypeIssues]  #32 (line in Coconut source)

            if _coconut.isinstance(self, Levitate) and _coconut.isinstance(other, Levitate):  #34 (line in Coconut source)
                _coconut_case_x_0 = self.x  #34 (line in Coconut source)
                _coconut_case_y_0 = other.x  #34 (line in Coconut source)
                return Levitate(join(_coconut_case_x_0, _coconut_case_y_0))  #34 (line in Coconut source)
            if _coconut.isinstance(self, Bottom):  # type: ignore  #35 (line in Coconut source)
                _coconut_case_y_1 = other  # type: ignore  #35 (line in Coconut source)
                return _coconut_case_y_1  # type: ignore  #35 (line in Coconut source)
            if _coconut.isinstance(other, Bottom):  # type: ignore  #36 (line in Coconut source)
                _coconut_case_x_1 = self  # type: ignore  #36 (line in Coconut source)
                return _coconut_case_x_1  # type: ignore  #36 (line in Coconut source)
            return Top()  #37 (line in Coconut source)

    else:  #32 (line in Coconut source)
        @_coconut_match_params('2 self, other')  #32 (line in Coconut source)
        def __or__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #32 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #32 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #32 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #32 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #32 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #32 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #32 (line in Coconut source)
            if not _coconut_match_check_1:  #34 (line in Coconut source)
                if _coconut_match_args_len == 2:  #34 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0]  #34 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[1]  #34 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_3, Levitate)) and (_coconut.isinstance(_coconut_match_temp_4, Levitate)):  #34 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_data_fields(_coconut_match_temp_3, Levitate, 'Levitate', 1)  #34 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_data_fields(_coconut_match_temp_4, Levitate, 'Levitate', 1)  #34 (line in Coconut source)
                        if (_coconut_match_temp_5 is not None) and (_coconut_match_temp_6 is not None):  #34 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_5[0]  #34 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_6[0]  #34 (line in Coconut source)
                            if not _coconut_match_kwargs:  #34 (line in Coconut source)
                                _coconut_match_check_1 = True  #34 (line in Coconut source)
                if _coconut_match_check_1:  #34 (line in Coconut source)
                    x = _coconut_match_set_name_x  #34 (line in Coconut source)
                    y = _coconut_match_set_name_y  #34 (line in Coconut source)

                    return Levitate(join(x, y))  #34 (line in Coconut source)

            if not _coconut_match_check_1:  # type: ignore  #35 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  # type: ignore  #35 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  # type: ignore  #35 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[0]  # type: ignore  #35 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  # type: ignore  #35 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_7, Bottom):  # type: ignore  #35 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_data_fields(_coconut_match_temp_7, Bottom, 'Bottom', 0)  # type: ignore  #35 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_8  # type: ignore  #35 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  # type: ignore  #35 (line in Coconut source)
                            if not _coconut_match_kwargs:  # type: ignore  #35 (line in Coconut source)
                                _coconut_match_check_1 = True  # type: ignore  #35 (line in Coconut source)
                if _coconut_match_check_1:  # type: ignore  #35 (line in Coconut source)
                    y = _coconut_match_set_name_y  # type: ignore  #35 (line in Coconut source)

                    return y  # type: ignore  #35 (line in Coconut source)

            if not _coconut_match_check_1:  # type: ignore  #36 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  # type: ignore  #36 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  # type: ignore  #36 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  # type: ignore  #36 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[1]  # type: ignore  #36 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_10, Bottom):  # type: ignore  #36 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_data_fields(_coconut_match_temp_10, Bottom, 'Bottom', 0)  # type: ignore  #36 (line in Coconut source)
                        if _coconut_match_temp_11 is not None:  # type: ignore  #36 (line in Coconut source)
                            if not _coconut_match_kwargs:  # type: ignore  #36 (line in Coconut source)
                                _coconut_match_check_1 = True  # type: ignore  #36 (line in Coconut source)
                if _coconut_match_check_1:  # type: ignore  #36 (line in Coconut source)
                    x = _coconut_match_set_name_x  # type: ignore  #36 (line in Coconut source)

                    return x  # type: ignore  #36 (line in Coconut source)

            if not _coconut_match_check_1:  #37 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #37 (line in Coconut source)
                if _coconut_match_args_len == 2:  #37 (line in Coconut source)
                    if not _coconut_match_kwargs:  #37 (line in Coconut source)
                        _coconut_match_check_1 = True  #37 (line in Coconut source)
                if _coconut_match_check_1:  #37 (line in Coconut source)

                    return Top()  #37 (line in Coconut source)


            if _coconut_match_check_1 is False:  #32 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __or__[B]', _coconut_match_args, _coconut_match_kwargs)  #32 (line in Coconut source)




    if TYPE_CHECKING:  #39 (line in Coconut source)
        def __and__(self: _coconut.typing.Union[Bottom[_coconut_typevar_A_0], Levitate[_coconut_typevar_A_0], Top[_coconut_typevar_A_0]], other: Levitated[_coconut_typevar_B_2]) -> Levitated[_coconut.Union[_coconut_typevar_A_0, _coconut_typevar_B_2]]:  # pyright: ignore[reportGeneralTypeIssues]  #39 (line in Coconut source)

            if _coconut.isinstance(self, Levitate) and _coconut.isinstance(other, Levitate):  #41 (line in Coconut source)
                _coconut_case_x_2 = self.x  #41 (line in Coconut source)
                _coconut_case_y_2 = other.x  #41 (line in Coconut source)
                return Levitate(meet(_coconut_case_x_2, _coconut_case_y_2))  #41 (line in Coconut source)
            if _coconut.isinstance(self, Top):  # type: ignore  #42 (line in Coconut source)
                _coconut_case_y_3 = other  # type: ignore  #42 (line in Coconut source)
                return _coconut_case_y_3  # type: ignore  #42 (line in Coconut source)
            if _coconut.isinstance(other, Top):  # type: ignore  #43 (line in Coconut source)
                _coconut_case_x_3 = self  # type: ignore  #43 (line in Coconut source)
                return _coconut_case_x_3  # type: ignore  #43 (line in Coconut source)
            return Bottom()  #44 (line in Coconut source)

    else:  #39 (line in Coconut source)
        @_coconut_match_params('2 self, other')  #39 (line in Coconut source)
        def __and__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #39 (line in Coconut source)

            _coconut_match_check_2 = False  # type: _coconut.bool  #39 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #39 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #39 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #39 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #39 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #39 (line in Coconut source)
            if not _coconut_match_check_2:  #41 (line in Coconut source)
                if _coconut_match_args_len == 2:  #41 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[0]  #41 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[1]  #41 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_12, Levitate)) and (_coconut.isinstance(_coconut_match_temp_13, Levitate)):  #41 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_data_fields(_coconut_match_temp_12, Levitate, 'Levitate', 1)  #41 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_data_fields(_coconut_match_temp_13, Levitate, 'Levitate', 1)  #41 (line in Coconut source)
                        if (_coconut_match_temp_14 is not None) and (_coconut_match_temp_15 is not None):  #41 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_14[0]  #41 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_15[0]  #41 (line in Coconut source)
                            if not _coconut_match_kwargs:  #41 (line in Coconut source)
                                _coconut_match_check_2 = True  #41 (line in Coconut source)
                if _coconut_match_check_2:  #41 (line in Coconut source)
                    x = _coconut_match_set_name_x  #41 (line in Coconut source)
                    y = _coconut_match_set_name_y  #41 (line in Coconut source)

                    return Levitate(meet(x, y))  #41 (line in Coconut source)

            if not _coconut_match_check_2:  # type: ignore  #42 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  # type: ignore  #42 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  # type: ignore  #42 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[0]  # type: ignore  #42 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  # type: ignore  #42 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_16, Top):  # type: ignore  #42 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_data_fields(_coconut_match_temp_16, Top, 'Top', 0)  # type: ignore  #42 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_17  # type: ignore  #42 (line in Coconut source)
                        if _coconut_match_temp_18 is not None:  # type: ignore  #42 (line in Coconut source)
                            if not _coconut_match_kwargs:  # type: ignore  #42 (line in Coconut source)
                                _coconut_match_check_2 = True  # type: ignore  #42 (line in Coconut source)
                if _coconut_match_check_2:  # type: ignore  #42 (line in Coconut source)
                    y = _coconut_match_set_name_y  # type: ignore  #42 (line in Coconut source)

                    return y  # type: ignore  #42 (line in Coconut source)

            if not _coconut_match_check_2:  # type: ignore  #43 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  # type: ignore  #43 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  # type: ignore  #43 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  # type: ignore  #43 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[1]  # type: ignore  #43 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_19, Top):  # type: ignore  #43 (line in Coconut source)
                        _coconut_match_temp_20 = _coconut_match_data_fields(_coconut_match_temp_19, Top, 'Top', 0)  # type: ignore  #43 (line in Coconut source)
                        if _coconut_match_temp_20 is not None:  # type: ignore  #43 (line in Coconut source)
                            if not _coconut_match_kwargs:  # type: ignore  #43 (line in Coconut source)
                                _coconut_match_check_2 = True  # type: ignore  #43 (line in Coconut source)
                if _coconut_match_check_2:  # type: ignore  #43 (line in Coconut source)
                    x = _coconut_match_set_name_x  # type: ignore  #43 (line in Coconut source)

                    return x  # type: ignore  #43 (line in Coconut source)

            if not _coconut_match_check_2:  #44 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #44 (line in Coconut source)
                if _coconut_match_args_len == 2:  #44 (line in Coconut source)
                    if not _coconut_match_kwargs:  #44 (line in Coconut source)
                        _coconut_match_check_2 = True  #44 (line in Coconut source)
                if _coconut_match_check_2:  #44 (line in Coconut source)

                    return Bottom()  #44 (line in Coconut source)


            if _coconut_match_check_2 is False:  #39 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __and__[B]', _coconut_match_args, _coconut_match_kwargs)  #39 (line in Coconut source)




    @staticmethod  #46 (line in Coconut source)
    def __bottom__() -> Levitated[T.Any]:  #47 (line in Coconut source)
        return Bottom()  #47 (line in Coconut source)


    @staticmethod  #49 (line in Coconut source)
    def __top__() -> Levitated[T.Any]:  #50 (line in Coconut source)
        return Top()  #50 (line in Coconut source)


    if TYPE_CHECKING:  #52 (line in Coconut source)
        @_coconut_tco  #52 (line in Coconut source)
        def __leq__(self: _coconut.typing.Union[Bottom[_coconut_typevar_A_0], Levitate[_coconut_typevar_A_0], Top[_coconut_typevar_A_0]], other: Levitated[T.Any]) -> bool:  # pyright: ignore[reportGeneralTypeIssues]  #52 (line in Coconut source)

            _coconut_case_item_0 = other  #54 (line in Coconut source)
            if _coconut.isinstance(self, Levitate) and _coconut.bool():  #54 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_0, Levitate)  #54 (line in Coconut source)
                _coconut_case_x_4 = self.x  #54 (line in Coconut source)
                _coconut_case_y_4 = _coconut_case_item_0.x  #54 (line in Coconut source)
                return leq(_coconut_case_x_4, _coconut_case_y_4)  #54 (line in Coconut source)
            _coconut_case_x_5 = self  #55 (line in Coconut source)
            _coconut_case_y_5 = other  #55 (line in Coconut source)
            return (_coconut.isinstance)(_coconut_case_x_5, Bottom) or (_coconut.isinstance)(_coconut_case_y_5, Top)  #55 (line in Coconut source)


    else:  #52 (line in Coconut source)
        @_coconut_tco  #52 (line in Coconut source)
        @_coconut_match_params('2 self, other', {"other": 'Levitated[T.Any]', "return": 'bool'}, classdict=_coconut.locals())  #52 (line in Coconut source)
        def __leq__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #52 (line in Coconut source)

            _coconut_match_check_3 = False  # type: _coconut.bool  #52 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #52 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #52 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #52 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #52 (line in Coconut source)
            if not _coconut_match_check_3:  #54 (line in Coconut source)
                if _coconut_match_args_len == 2:  #54 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[0]  #54 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[1]  #54 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_21, Levitate)) and (_coconut.isinstance(_coconut_match_temp_22, Levitate)):  #54 (line in Coconut source)
                        _coconut_match_temp_23 = _coconut_match_data_fields(_coconut_match_temp_21, Levitate, 'Levitate', 1)  #54 (line in Coconut source)
                        _coconut_match_temp_24 = _coconut_match_data_fields(_coconut_match_temp_22, Levitate, 'Levitate', 1)  #54 (line in Coconut source)
                        if (_coconut_match_temp_23 is not None) and (_coconut_match_temp_24 is not None):  #54 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_23[0]  #54 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_24[0]  #54 (line in Coconut source)
                            if not _coconut_match_kwargs:  #54 (line in Coconut source)
                                _coconut_match_check_3 = True  #54 (line in Coconut source)
                if _coconut_match_check_3:  #54 (line in Coconut source)
                    x = _coconut_match_set_name_x  #54 (line in Coconut source)
                    y = _coconut_match_set_name_y  #54 (line in Coconut source)

                    return _coconut_tail_call_of(leq)(x, y)  #54 (line in Coconut source)

            if not _coconut_match_check_3:  #55 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #55 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #55 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #55 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_25  #55 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_26  #55 (line in Coconut source)
                    if not _coconut_match_kwargs:  #55 (line in Coconut source)
                        _coconut_match_check_3 = True  #55 (line in Coconut source)
                if _coconut_match_check_3:  #55 (line in Coconut source)
                    x = _coconut_match_set_name_x  #55 (line in Coconut source)
                    y = _coconut_match_set_name_y  #55 (line in Coconut source)

                    return (_coconut.isinstance)(x, Bottom) or (_coconut.isinstance)(y, Top)  #55 (line in Coconut source)



            if _coconut_match_check_3 is False:  #52 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __leq__', _coconut_match_args, _coconut_match_kwargs)  #52 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #15 (line in Coconut source)
class Bottom(_coconut_union_Levitated[_coconut_typevar_A_0], _coconut.collections.namedtuple("Bottom", ()), _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #19 (line in Coconut source)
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

if TYPE_CHECKING:  #20 (line in Coconut source)
    class _coconut_data_fields_Levitate(_coconut.typing.Tuple['_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #20 (line in Coconut source)
        __match_args__ = ('x',)  #20 (line in Coconut source)
        def __new__(cls, x: '_coconut_typevar_A_0'):  #20 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #20 (line in Coconut source)
        @_coconut.property  #20 (line in Coconut source)
        def x(self) -> '_coconut_typevar_A_0':  #20 (line in Coconut source)
            raise _coconut.NotImplementedError()  #20 (line in Coconut source)
else:  #20 (line in Coconut source)
    class _coconut_data_fields_Levitate(_coconut.NamedTuple("Levitate", [("x", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #20 (line in Coconut source)
        __slots__ = ()  #20 (line in Coconut source)
class Levitate(_coconut_union_Levitated[_coconut_typevar_A_0], _coconut_data_fields_Levitate[_coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #20 (line in Coconut source)
    __slots__ = ()  #20 (line in Coconut source)
    _coconut_is_data = True  #20 (line in Coconut source)
    __match_args__ = ('x',)  #20 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #20 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #20 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #20 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #20 (line in Coconut source)
    def __eq__(self, other):  #20 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #20 (line in Coconut source)
    def __hash__(self):  #20 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #20 (line in Coconut source)
    if not TYPE_CHECKING:  #20 (line in Coconut source)
        x: _coconut_typevar_A_0  #20 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #20 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #20 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #20 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #20 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #20 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #20 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #20 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #20 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #20 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #20 (line in Coconut source)
        __iter_getitem__ = None  #20 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #20 (line in Coconut source)
class Top(_coconut_union_Levitated[_coconut_typevar_A_0], _coconut.collections.namedtuple("Top", ()), _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #21 (line in Coconut source)
    __slots__ = ()  #21 (line in Coconut source)
    _coconut_is_data = True  #21 (line in Coconut source)
    __match_args__ = ()  #21 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #21 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #21 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #21 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #21 (line in Coconut source)
    def __eq__(self, other):  #21 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #21 (line in Coconut source)
    def __hash__(self):  #21 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #21 (line in Coconut source)
    if not TYPE_CHECKING:  #21 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #21 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #21 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #21 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #21 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #21 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #21 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #21 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #21 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #21 (line in Coconut source)
        __iter_getitem__ = None  #21 (line in Coconut source)


if TYPE_CHECKING:  #15 (line in Coconut source)
    Levitated: _coconut.typing.TypeAlias = _coconut.typing.Union[Bottom[_coconut_typevar_A_0], Levitate[_coconut_typevar_A_0], Top[_coconut_typevar_A_0]]  #15 (line in Coconut source)
else:  #15 (line in Coconut source)
    _coconut_union_Levitated.__union_variants__ = (Bottom, Levitate, Top)  #15 (line in Coconut source)
    _coconut_union_Levitated.__union__ = _coconut_union_Levitated  #15 (line in Coconut source)
    Levitated = _coconut_union_Levitated  #15 (line in Coconut source)

if TYPE_CHECKING:  #58 (line in Coconut source)
    _coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #58 (line in Coconut source)
    _coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #58 (line in Coconut source)
    @_coconut_tco  #58 (line in Coconut source)
    def foldLevitated(least: _coconut_typevar_B_3, func: _coconut.typing.Callable[[_coconut_typevar_A_1], _coconut_typevar_B_3], greatest: _coconut_typevar_B_3, x: Levitated[_coconut_typevar_A_1]) -> _coconut_typevar_B_3:  #58 (line in Coconut source)
        """
    foldLevitated :: b -> (a -> b) -> b -> Levitated a -> b
    """  #58 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #58 (line in Coconut source)
            if _coconut.isinstance(x, Bottom) or _coconut.isinstance(x, Levitate) or _coconut.isinstance(x, Top):  #58 (line in Coconut source)
                pass  #58 (line in Coconut source)
            else:  #58 (line in Coconut source)
                _coconut.match_must_be_total(x)  #58 (line in Coconut source)
        if _coconut.isinstance(x, Bottom):  #63 (line in Coconut source)
            return least  #63 (line in Coconut source)
        if _coconut.isinstance(x, Levitate):  #64 (line in Coconut source)
            _coconut_case_x_6 = x.x  #64 (line in Coconut source)
            return func(_coconut_case_x_6)  #64 (line in Coconut source)
        if _coconut.isinstance(x, Top):  #65 (line in Coconut source)
            return greatest  #65 (line in Coconut source)


        raise _coconut.NotImplementedError  #58 (line in Coconut source)
else:  #58 (line in Coconut source)
    @_coconut_tco  #58 (line in Coconut source)
    @_coconut_match_params('4 least, func, greatest, x')  #58 (line in Coconut source)
    def foldLevitated(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #58 (line in Coconut source)
        """
    foldLevitated :: b -> (a -> b) -> b -> Levitated a -> b
    """  #58 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #58 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #58 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #58 (line in Coconut source)
        if not _coconut_match_check_4:  #63 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("least" not in _coconut_match_kwargs):  #63 (line in Coconut source)
                _coconut_match_set_name_least = _coconut_match_args[0]  #63 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[3]  #63 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_27, Bottom):  #63 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_data_fields(_coconut_match_temp_27, Bottom, 'Bottom', 0)  #63 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #63 (line in Coconut source)
                        if not _coconut_match_kwargs:  #63 (line in Coconut source)
                            _coconut_match_check_4 = True  #63 (line in Coconut source)
            if _coconut_match_check_4:  #63 (line in Coconut source)
                least = _coconut_match_set_name_least  #63 (line in Coconut source)

                return least  #63 (line in Coconut source)

        if not _coconut_match_check_4:  #64 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("func" not in _coconut_match_kwargs):  #64 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[1]  #64 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[3]  #64 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_29, Levitate):  #64 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_data_fields(_coconut_match_temp_29, Levitate, 'Levitate', 1)  #64 (line in Coconut source)
                    if _coconut_match_temp_30 is not None:  #64 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_30[0]  #64 (line in Coconut source)
                        if not _coconut_match_kwargs:  #64 (line in Coconut source)
                            _coconut_match_check_4 = True  #64 (line in Coconut source)
            if _coconut_match_check_4:  #64 (line in Coconut source)
                func = _coconut_match_set_name_func  #64 (line in Coconut source)
                x = _coconut_match_set_name_x  #64 (line in Coconut source)

                return _coconut_tail_call_of(func)(x)  #64 (line in Coconut source)

        if not _coconut_match_check_4:  #65 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("greatest" not in _coconut_match_kwargs):  #65 (line in Coconut source)
                _coconut_match_set_name_greatest = _coconut_match_args[2]  #65 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[3]  #65 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_31, Top):  #65 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_data_fields(_coconut_match_temp_31, Top, 'Top', 0)  #65 (line in Coconut source)
                    if _coconut_match_temp_32 is not None:  #65 (line in Coconut source)
                        if not _coconut_match_kwargs:  #65 (line in Coconut source)
                            _coconut_match_check_4 = True  #65 (line in Coconut source)
            if _coconut_match_check_4:  #65 (line in Coconut source)
                greatest = _coconut_match_set_name_greatest  #65 (line in Coconut source)

                return greatest  #65 (line in Coconut source)



        if _coconut_match_check_4 is False:  #58 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def foldLevitated[A, B]', _coconut_match_args, _coconut_match_kwargs)  #58 (line in Coconut source)




_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #68 (line in Coconut source)

@_coconut_tco  #71 (line in Coconut source)
def retractLevitated(x: Levitated[_coconut_typevar_A_2]) -> _coconut_typevar_A_2:  #68 (line in Coconut source)
    """
    retractLevitated :: (BoundedMeetSemiLattice a, BoundedJoinSemiLattice a) => Levitated a -> a
    """  #71 (line in Coconut source)
    return _coconut_tail_call_of(foldLevitated)(bottom, ident, top, x)  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(retractLevitated)  #68 (line in Coconut source)


__all__ = [  #75 (line in Coconut source)
    "Levitated",  #76 (line in Coconut source)
    "foldLevitated",  #77 (line in Coconut source)
    "retractLevitated",  #78 (line in Coconut source)
    "Bottom",  #79 (line in Coconut source)
    "Levitate",  #80 (line in Coconut source)
    "Top"]  #81 (line in Coconut source)
