#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa64b1de5

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../prelude-source/Bound/Var.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Bound.Var (the bound package): a variable that's either bound by the scope
that it's in, or free there.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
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

from prelude.base.classes import fmap  #8 (line in Coconut source)
from prelude.base.classes import Monadic  #8 (line in Coconut source)
from prelude.base.classes import pure  #8 (line in Coconut source)
from prelude.base.deriving import deriving  #9 (line in Coconut source)
from prelude.base.deriving import Ord  #9 (line in Coconut source)
from prelude.base.deriving import Read  #9 (line in Coconut source)
from prelude.base.types import Either  #10 (line in Coconut source)
from prelude.base.types import Just  #10 (line in Coconut source)
from prelude.base.types import Left  #10 (line in Coconut source)
from prelude.base.types import nothing  #10 (line in Coconut source)
from prelude.base.types import Right  #10 (line in Coconut source)
from prelude.Control.Lens.Prism import prism_  #11 (line in Coconut source)
from prelude.Control.Lens.Type import Prism  #12 (line in Coconut source)


_coconut_typevar_N_0 = _coconut.typing.TypeVar("_coconut_typevar_N_0", infer_variance=True)  #16 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #16 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #24 (line in Coconut source)
_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #29 (line in Coconut source)
if TYPE_CHECKING: _coconut_union_type_Var: 'Var[_coconut.typing.Any, _coconut.typing.Any]'  #16 (line in Coconut source)
@deriving(Ord, Read)  #15 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('Var'))  #16 (line in Coconut source)
class _coconut_union_Var(_coconut.union_base, Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_N_0, _coconut_typevar_A_0]):  #16 (line in Coconut source)
    """
    data Var b a = B b | F a
    """  #19 (line in Coconut source)
    __slots__ = ()  #16 (line in Coconut source)
    if TYPE_CHECKING:  #16 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Var[_coconut.typing.Any, _coconut.typing.Any]], ...]]'  #16 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Var[_coconut.typing.Any, _coconut.typing.Any]]]'  #16 (line in Coconut source)
    else:  #16 (line in Coconut source)
        _coconut_union_variants = ('B', 'F')  #16 (line in Coconut source)

    if TYPE_CHECKING:  #24 (line in Coconut source)
        def __fmap__(self: _coconut.typing.Union[B[_coconut_typevar_N_0, _coconut_typevar_A_0], F[_coconut_typevar_N_0, _coconut_typevar_A_0]], func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_C_0]) -> Var[_coconut_typevar_N_0, _coconut_typevar_C_0]:  # pyright: ignore[reportGeneralTypeIssues]  #24 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #24 (line in Coconut source)
                if _coconut.isinstance(self, F) or _coconut.isinstance(self, B):  #24 (line in Coconut source)
                    pass  #24 (line in Coconut source)
                else:  #24 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #24 (line in Coconut source)
            if _coconut.isinstance(self, F):  #26 (line in Coconut source)
                a = self.free  #26 (line in Coconut source)
                return F(func(a))  #26 (line in Coconut source)
            if _coconut.isinstance(self, B):  #27 (line in Coconut source)
                b = self.bound  #27 (line in Coconut source)
                return B(b)  #27 (line in Coconut source)

            raise _coconut.NotImplementedError  #24 (line in Coconut source)
    else:  #24 (line in Coconut source)
        @_coconut_match_params('1 self, func')  #24 (line in Coconut source)
        def __fmap__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #24 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #24 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #24 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #24 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #24 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #24 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #24 (line in Coconut source)
            if not _coconut_match_check_0:  #26 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #26 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #26 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #26 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #26 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, F):  #26 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_data_fields(_coconut_match_temp_0, F, 'F', 1)  #26 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_1  #26 (line in Coconut source)
                        if _coconut_match_temp_2 is not None:  #26 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_2[0]  #26 (line in Coconut source)
                            if not _coconut_match_kwargs:  #26 (line in Coconut source)
                                _coconut_match_check_0 = True  #26 (line in Coconut source)
                if _coconut_match_check_0:  #26 (line in Coconut source)
                    a = _coconut_match_set_name_a  #26 (line in Coconut source)
                    func = _coconut_match_set_name_func  #26 (line in Coconut source)

                    return F(func(a))  #26 (line in Coconut source)

            if not _coconut_match_check_0:  #27 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #27 (line in Coconut source)
                if _coconut_match_args_len == 2:  #27 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0]  #27 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_3, B):  #27 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_data_fields(_coconut_match_temp_3, B, 'B', 1)  #27 (line in Coconut source)
                        if _coconut_match_temp_4 is not None:  #27 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_4[0]  #27 (line in Coconut source)
                            if not _coconut_match_kwargs:  #27 (line in Coconut source)
                                _coconut_match_check_0 = True  #27 (line in Coconut source)
                if _coconut_match_check_0:  #27 (line in Coconut source)
                    b = _coconut_match_set_name_b  #27 (line in Coconut source)

                    return B(b)  #27 (line in Coconut source)


            if _coconut_match_check_0 is False:  #24 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __fmap__[C]', _coconut_match_args, _coconut_match_kwargs)  #24 (line in Coconut source)




    if TYPE_CHECKING:  #29 (line in Coconut source)
        @_coconut_tco  #29 (line in Coconut source)
        def __bind__(self: _coconut.typing.Union[B[_coconut_typevar_N_0, _coconut_typevar_A_0], F[_coconut_typevar_N_0, _coconut_typevar_A_0]], func: _coconut.typing.Callable[[_coconut_typevar_A_0], Var[_coconut_typevar_N_0, _coconut_typevar_C_1]]) -> Var[_coconut_typevar_N_0, _coconut_typevar_C_1]:  # pyright: ignore[reportGeneralTypeIssues]  #29 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #29 (line in Coconut source)
                if _coconut.isinstance(self, F) or _coconut.isinstance(self, B):  #29 (line in Coconut source)
                    pass  #29 (line in Coconut source)
                else:  #29 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #29 (line in Coconut source)
            if _coconut.isinstance(self, F):  #31 (line in Coconut source)
                a = self.free  #31 (line in Coconut source)
                return func(a)  #31 (line in Coconut source)
            if _coconut.isinstance(self, B):  #32 (line in Coconut source)
                b = self.bound  #32 (line in Coconut source)
                return B(b)  #32 (line in Coconut source)

            raise _coconut.NotImplementedError  #29 (line in Coconut source)
    else:  #29 (line in Coconut source)
        @_coconut_tco  #29 (line in Coconut source)
        @_coconut_match_params('1 self, func')  #29 (line in Coconut source)
        def __bind__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #29 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #29 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #29 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #29 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #29 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #29 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #29 (line in Coconut source)
            if not _coconut_match_check_1:  #31 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #31 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #31 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[0]  #31 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #31 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_5, F):  #31 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_data_fields(_coconut_match_temp_5, F, 'F', 1)  #31 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_6  #31 (line in Coconut source)
                        if _coconut_match_temp_7 is not None:  #31 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_7[0]  #31 (line in Coconut source)
                            if not _coconut_match_kwargs:  #31 (line in Coconut source)
                                _coconut_match_check_1 = True  #31 (line in Coconut source)
                if _coconut_match_check_1:  #31 (line in Coconut source)
                    a = _coconut_match_set_name_a  #31 (line in Coconut source)
                    func = _coconut_match_set_name_func  #31 (line in Coconut source)

                    return _coconut_tail_call_of(func)(a)  #31 (line in Coconut source)

            if not _coconut_match_check_1:  #32 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #32 (line in Coconut source)
                if _coconut_match_args_len == 2:  #32 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0]  #32 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_8, B):  #32 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_data_fields(_coconut_match_temp_8, B, 'B', 1)  #32 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #32 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_9[0]  #32 (line in Coconut source)
                            if not _coconut_match_kwargs:  #32 (line in Coconut source)
                                _coconut_match_check_1 = True  #32 (line in Coconut source)
                if _coconut_match_check_1:  #32 (line in Coconut source)
                    b = _coconut_match_set_name_b  #32 (line in Coconut source)

                    return B(b)  #32 (line in Coconut source)


            if _coconut_match_check_1 is False:  #29 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __bind__[C]', _coconut_match_args, _coconut_match_kwargs)  #29 (line in Coconut source)




    if TYPE_CHECKING:  #34 (line in Coconut source)
        def __toList__(self: _coconut.typing.Union[B[_coconut_typevar_N_0, _coconut_typevar_A_0], F[_coconut_typevar_N_0, _coconut_typevar_A_0]]) -> _coconut.typing.Sequence[_coconut_typevar_A_0]:  # pyright: ignore[reportGeneralTypeIssues]  #34 (line in Coconut source)

            if _coconut.isinstance(self, F):  #36 (line in Coconut source)
                a = self.free  #36 (line in Coconut source)
                return [a,]  #36 (line in Coconut source)
            return []  #37 (line in Coconut source)

    else:  #34 (line in Coconut source)
        @_coconut_match_params('1 self', {"return": '_coconut.typing.Sequence[_coconut_typevar_A_0]'}, classdict=_coconut.locals())  #34 (line in Coconut source)
        def __toList__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #34 (line in Coconut source)

            _coconut_match_check_2 = False  # type: _coconut.bool  #34 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #34 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #34 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #34 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #34 (line in Coconut source)
            if not _coconut_match_check_2:  #36 (line in Coconut source)
                if _coconut_match_args_len == 1:  #36 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0]  #36 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_10, F):  #36 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_data_fields(_coconut_match_temp_10, F, 'F', 1)  #36 (line in Coconut source)
                        if _coconut_match_temp_11 is not None:  #36 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_11[0]  #36 (line in Coconut source)
                            if not _coconut_match_kwargs:  #36 (line in Coconut source)
                                _coconut_match_check_2 = True  #36 (line in Coconut source)
                if _coconut_match_check_2:  #36 (line in Coconut source)
                    a = _coconut_match_set_name_a  #36 (line in Coconut source)

                    return [a,]  #36 (line in Coconut source)

            if not _coconut_match_check_2:  #37 (line in Coconut source)
                if _coconut_match_args_len == 1:  #37 (line in Coconut source)
                    if not _coconut_match_kwargs:  #37 (line in Coconut source)
                        _coconut_match_check_2 = True  #37 (line in Coconut source)
                if _coconut_match_check_2:  #37 (line in Coconut source)

                    return []  #37 (line in Coconut source)


            if _coconut_match_check_2 is False:  #34 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __toList__', _coconut_match_args, _coconut_match_kwargs)  #34 (line in Coconut source)




    if TYPE_CHECKING:  #39 (line in Coconut source)
        @_coconut_tco  #39 (line in Coconut source)
        def __traverse__(self: _coconut.typing.Union[B[_coconut_typevar_N_0, _coconut_typevar_A_0], F[_coconut_typevar_N_0, _coconut_typevar_A_0]], func: T.Any) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #39 (line in Coconut source)

            if _coconut.isinstance(self, F):  #41 (line in Coconut source)
                a = self.free  #41 (line in Coconut source)
                return fmap(F, func(a))  #41 (line in Coconut source)
            b = self  #42 (line in Coconut source)
            return pure(b)  #42 (line in Coconut source)

    else:  #39 (line in Coconut source)
        @_coconut_tco  #39 (line in Coconut source)
        @_coconut_match_params('1 self, func', {"func": 'T.Any', "return": 'T.Any'}, classdict=_coconut.locals())  #39 (line in Coconut source)
        def __traverse__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #39 (line in Coconut source)

            _coconut_match_check_3 = False  # type: _coconut.bool  #39 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #39 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #39 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #39 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #39 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #39 (line in Coconut source)
            if not _coconut_match_check_3:  #41 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #41 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #41 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[0]  #41 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #41 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_12, F):  #41 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut_match_data_fields(_coconut_match_temp_12, F, 'F', 1)  #41 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_13  #41 (line in Coconut source)
                        if _coconut_match_temp_14 is not None:  #41 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_14[0]  #41 (line in Coconut source)
                            if not _coconut_match_kwargs:  #41 (line in Coconut source)
                                _coconut_match_check_3 = True  #41 (line in Coconut source)
                if _coconut_match_check_3:  #41 (line in Coconut source)
                    a = _coconut_match_set_name_a  #41 (line in Coconut source)
                    func = _coconut_match_set_name_func  #41 (line in Coconut source)

                    return _coconut_tail_call_of(fmap)(F, func(a))  #41 (line in Coconut source)

            if not _coconut_match_check_3:  #42 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #42 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("b" not in _coconut_match_kwargs):  #42 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_match_args[0]  #42 (line in Coconut source)
                    if not _coconut_match_kwargs:  #42 (line in Coconut source)
                        _coconut_match_check_3 = True  #42 (line in Coconut source)
                if _coconut_match_check_3:  #42 (line in Coconut source)
                    b = _coconut_match_set_name_b  #42 (line in Coconut source)

                    return _coconut_tail_call_of(pure)(b)  #42 (line in Coconut source)


            if _coconut_match_check_3 is False:  #39 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __traverse__', _coconut_match_args, _coconut_match_kwargs)  #39 (line in Coconut source)




    if TYPE_CHECKING:  #44 (line in Coconut source)
        def __bimap__(self: _coconut.typing.Union[B[_coconut_typevar_N_0, _coconut_typevar_A_0], F[_coconut_typevar_N_0, _coconut_typevar_A_0]], on_bound: T.Any, on_free: T.Any) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #44 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #44 (line in Coconut source)
                if _coconut.isinstance(self, B) or _coconut.isinstance(self, F):  #44 (line in Coconut source)
                    pass  #44 (line in Coconut source)
                else:  #44 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #44 (line in Coconut source)
            if _coconut.isinstance(self, B):  #46 (line in Coconut source)
                b = self.bound  #46 (line in Coconut source)
                return B(on_bound(b))  #46 (line in Coconut source)
            if _coconut.isinstance(self, F):  #47 (line in Coconut source)
                a = self.free  #47 (line in Coconut source)
                return F(on_free(a))  #47 (line in Coconut source)

            raise _coconut.NotImplementedError  #44 (line in Coconut source)
    else:  #44 (line in Coconut source)
        @_coconut_match_params('1 self, on_bound, on_free', {"on_bound": 'T.Any', "on_free": 'T.Any', "return": 'T.Any'}, classdict=_coconut.locals())  #44 (line in Coconut source)
        def __bimap__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #44 (line in Coconut source)

            _coconut_match_check_4 = False  # type: _coconut.bool  #44 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #44 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #44 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #44 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #44 (line in Coconut source)
            if not _coconut_match_check_4:  #46 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("on_bound" not in _coconut_match_kwargs):  #46 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[0]  #46 (line in Coconut source)
                    _coconut_match_set_name_on_bound = _coconut_match_args[1]  #46 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_15, B):  #46 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut_match_data_fields(_coconut_match_temp_15, B, 'B', 1)  #46 (line in Coconut source)
                        if _coconut_match_temp_16 is not None:  #46 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_16[0]  #46 (line in Coconut source)
                            if not _coconut_match_kwargs:  #46 (line in Coconut source)
                                _coconut_match_check_4 = True  #46 (line in Coconut source)
                if _coconut_match_check_4:  #46 (line in Coconut source)
                    b = _coconut_match_set_name_b  #46 (line in Coconut source)
                    on_bound = _coconut_match_set_name_on_bound  #46 (line in Coconut source)

                    return B(on_bound(b))  #46 (line in Coconut source)

            if not _coconut_match_check_4:  #47 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("on_free" in _coconut_match_kwargs)):  #47 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[0]  #47 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("on_free")  #47 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_17, F):  #47 (line in Coconut source)
                        _coconut_match_temp_19 = _coconut_match_data_fields(_coconut_match_temp_17, F, 'F', 1)  #47 (line in Coconut source)
                        _coconut_match_set_name_on_free = _coconut_match_temp_18  #47 (line in Coconut source)
                        if _coconut_match_temp_19 is not None:  #47 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_19[0]  #47 (line in Coconut source)
                            if not _coconut_match_kwargs:  #47 (line in Coconut source)
                                _coconut_match_check_4 = True  #47 (line in Coconut source)
                if _coconut_match_check_4:  #47 (line in Coconut source)
                    a = _coconut_match_set_name_a  #47 (line in Coconut source)
                    on_free = _coconut_match_set_name_on_free  #47 (line in Coconut source)

                    return F(on_free(a))  #47 (line in Coconut source)


            if _coconut_match_check_4 is False:  #44 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __bimap__', _coconut_match_args, _coconut_match_kwargs)  #44 (line in Coconut source)




    if TYPE_CHECKING:  #49 (line in Coconut source)
        def __bitoList__(self: _coconut.typing.Union[B[_coconut_typevar_N_0, _coconut_typevar_A_0], F[_coconut_typevar_N_0, _coconut_typevar_A_0]]) -> _coconut.typing.Sequence[Either[_coconut_typevar_N_0, _coconut_typevar_A_0]]:  # pyright: ignore[reportGeneralTypeIssues]  #49 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #49 (line in Coconut source)
                if _coconut.isinstance(self, B) or _coconut.isinstance(self, F):  #49 (line in Coconut source)
                    pass  #49 (line in Coconut source)
                else:  #49 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #49 (line in Coconut source)
            if _coconut.isinstance(self, B):  #51 (line in Coconut source)
                b = self.bound  #51 (line in Coconut source)
                return [Left(b),]  #51 (line in Coconut source)
            if _coconut.isinstance(self, F):  #52 (line in Coconut source)
                a = self.free  #52 (line in Coconut source)
                return [Right(a),]  #52 (line in Coconut source)

            raise _coconut.NotImplementedError  #49 (line in Coconut source)
    else:  #49 (line in Coconut source)
        @_coconut_match_params('1 self', {"return": '_coconut.typing.Sequence[Either[_coconut_typevar_N_0, _coconut_typevar_A_0]]'}, classdict=_coconut.locals())  #49 (line in Coconut source)
        def __bitoList__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #49 (line in Coconut source)

            _coconut_match_check_5 = False  # type: _coconut.bool  #49 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #49 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #49 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #49 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #49 (line in Coconut source)
            if not _coconut_match_check_5:  #51 (line in Coconut source)
                if _coconut_match_args_len == 1:  #51 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_args[0]  #51 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_20, B):  #51 (line in Coconut source)
                        _coconut_match_temp_21 = _coconut_match_data_fields(_coconut_match_temp_20, B, 'B', 1)  #51 (line in Coconut source)
                        if _coconut_match_temp_21 is not None:  #51 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_21[0]  #51 (line in Coconut source)
                            if not _coconut_match_kwargs:  #51 (line in Coconut source)
                                _coconut_match_check_5 = True  #51 (line in Coconut source)
                if _coconut_match_check_5:  #51 (line in Coconut source)
                    b = _coconut_match_set_name_b  #51 (line in Coconut source)

                    return [Left(b),]  #51 (line in Coconut source)

            if not _coconut_match_check_5:  #52 (line in Coconut source)
                if _coconut_match_args_len == 1:  #52 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[0]  #52 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_22, F):  #52 (line in Coconut source)
                        _coconut_match_temp_23 = _coconut_match_data_fields(_coconut_match_temp_22, F, 'F', 1)  #52 (line in Coconut source)
                        if _coconut_match_temp_23 is not None:  #52 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_23[0]  #52 (line in Coconut source)
                            if not _coconut_match_kwargs:  #52 (line in Coconut source)
                                _coconut_match_check_5 = True  #52 (line in Coconut source)
                if _coconut_match_check_5:  #52 (line in Coconut source)
                    a = _coconut_match_set_name_a  #52 (line in Coconut source)

                    return [Right(a),]  #52 (line in Coconut source)


            if _coconut_match_check_5 is False:  #49 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __bitoList__', _coconut_match_args, _coconut_match_kwargs)  #49 (line in Coconut source)




    if TYPE_CHECKING:  #54 (line in Coconut source)
        @_coconut_tco  #54 (line in Coconut source)
        def __bitraverse__(self: _coconut.typing.Union[B[_coconut_typevar_N_0, _coconut_typevar_A_0], F[_coconut_typevar_N_0, _coconut_typevar_A_0]], on_bound: T.Any, on_free: T.Any) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #54 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_4() -> None:  #54 (line in Coconut source)
                if _coconut.isinstance(self, B) or _coconut.isinstance(self, F):  #54 (line in Coconut source)
                    pass  #54 (line in Coconut source)
                else:  #54 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #54 (line in Coconut source)
            if _coconut.isinstance(self, B):  #56 (line in Coconut source)
                b = self.bound  #56 (line in Coconut source)
                return fmap(B, on_bound(b))  #56 (line in Coconut source)
            if _coconut.isinstance(self, F):  #57 (line in Coconut source)
                a = self.free  #57 (line in Coconut source)
                return fmap(F, on_free(a))  #57 (line in Coconut source)

            raise _coconut.NotImplementedError  #54 (line in Coconut source)
    else:  #54 (line in Coconut source)
        @_coconut_tco  #54 (line in Coconut source)
        @_coconut_match_params('1 self, on_bound, on_free', {"on_bound": 'T.Any', "on_free": 'T.Any', "return": 'T.Any'}, classdict=_coconut.locals())  #54 (line in Coconut source)
        def __bitraverse__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #54 (line in Coconut source)

            _coconut_match_check_6 = False  # type: _coconut.bool  #54 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #54 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #54 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #54 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #54 (line in Coconut source)
            if not _coconut_match_check_6:  #56 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("on_bound" not in _coconut_match_kwargs):  #56 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[0]  #56 (line in Coconut source)
                    _coconut_match_set_name_on_bound = _coconut_match_args[1]  #56 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_24, B):  #56 (line in Coconut source)
                        _coconut_match_temp_25 = _coconut_match_data_fields(_coconut_match_temp_24, B, 'B', 1)  #56 (line in Coconut source)
                        if _coconut_match_temp_25 is not None:  #56 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_25[0]  #56 (line in Coconut source)
                            if not _coconut_match_kwargs:  #56 (line in Coconut source)
                                _coconut_match_check_6 = True  #56 (line in Coconut source)
                if _coconut_match_check_6:  #56 (line in Coconut source)
                    b = _coconut_match_set_name_b  #56 (line in Coconut source)
                    on_bound = _coconut_match_set_name_on_bound  #56 (line in Coconut source)

                    return _coconut_tail_call_of(fmap)(B, on_bound(b))  #56 (line in Coconut source)

            if not _coconut_match_check_6:  #57 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("on_free" in _coconut_match_kwargs)):  #57 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_args[0]  #57 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("on_free")  #57 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_26, F):  #57 (line in Coconut source)
                        _coconut_match_temp_28 = _coconut_match_data_fields(_coconut_match_temp_26, F, 'F', 1)  #57 (line in Coconut source)
                        _coconut_match_set_name_on_free = _coconut_match_temp_27  #57 (line in Coconut source)
                        if _coconut_match_temp_28 is not None:  #57 (line in Coconut source)
                            _coconut_match_set_name_a = _coconut_match_temp_28[0]  #57 (line in Coconut source)
                            if not _coconut_match_kwargs:  #57 (line in Coconut source)
                                _coconut_match_check_6 = True  #57 (line in Coconut source)
                if _coconut_match_check_6:  #57 (line in Coconut source)
                    a = _coconut_match_set_name_a  #57 (line in Coconut source)
                    on_free = _coconut_match_set_name_on_free  #57 (line in Coconut source)

                    return _coconut_tail_call_of(fmap)(F, on_free(a))  #57 (line in Coconut source)


            if _coconut_match_check_6 is False:  #54 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __bitraverse__', _coconut_match_args, _coconut_match_kwargs)  #54 (line in Coconut source)




    @staticmethod  #59 (line in Coconut source)
    def __pure__(a: T.Any) -> Var[T.Any, T.Any]:  #60 (line in Coconut source)
        return F(a)  #60 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #16 (line in Coconut source)
if TYPE_CHECKING:  #20 (line in Coconut source)
    class _coconut_data_fields_B(_coconut.typing.Tuple['_coconut_typevar_N_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_N_0, _coconut_typevar_A_0]):  #20 (line in Coconut source)
        __match_args__ = ('bound',)  #20 (line in Coconut source)
        def __new__(cls, bound: '_coconut_typevar_N_0') -> 'B[_coconut_typevar_N_0, _coconut.typing.Any]':  #20 (line in Coconut source)
            raise _coconut.NotImplementedError()  #20 (line in Coconut source)
        @_coconut.property  #20 (line in Coconut source)
        def bound(self) -> '_coconut_typevar_N_0':  #20 (line in Coconut source)
            raise _coconut.NotImplementedError()  #20 (line in Coconut source)
else:  #20 (line in Coconut source)
    class _coconut_data_fields_B(_coconut.NamedTuple("B", [("bound", '_coconut_typevar_N_0')]), _coconut.typing.Generic[_coconut_typevar_N_0, _coconut_typevar_A_0]):  #20 (line in Coconut source)
        __slots__ = ()  #20 (line in Coconut source)
class B(_coconut_union_Var[_coconut_typevar_N_0, _coconut_typevar_A_0], _coconut_data_fields_B[_coconut_typevar_N_0, _coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #20 (line in Coconut source)
    __slots__ = ()  #20 (line in Coconut source)
    _coconut_is_data = True  #20 (line in Coconut source)
    __match_args__ = ('bound',)  #20 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #20 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #20 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #20 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #20 (line in Coconut source)
    def __eq__(self, other):  #20 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #20 (line in Coconut source)
    def __hash__(self):  #20 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #20 (line in Coconut source)
    if not TYPE_CHECKING:  #20 (line in Coconut source)
        bound: _coconut_typevar_N_0  #20 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #20 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #20 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #20 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #20 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #20 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #20 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (bound,) = _coconut.data_field_getters(1)  #20 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #20 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #20 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #20 (line in Coconut source)
        __iter_getitem__ = None  #20 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('bound',))  #20 (line in Coconut source)
if TYPE_CHECKING:  #21 (line in Coconut source)
    class _coconut_data_fields_F(_coconut.typing.Tuple['_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_N_0, _coconut_typevar_A_0]):  #21 (line in Coconut source)
        __match_args__ = ('free',)  #21 (line in Coconut source)
        def __new__(cls, free: '_coconut_typevar_A_0') -> 'F[_coconut.typing.Any, _coconut_typevar_A_0]':  #21 (line in Coconut source)
            raise _coconut.NotImplementedError()  #21 (line in Coconut source)
        @_coconut.property  #21 (line in Coconut source)
        def free(self) -> '_coconut_typevar_A_0':  #21 (line in Coconut source)
            raise _coconut.NotImplementedError()  #21 (line in Coconut source)
else:  #21 (line in Coconut source)
    class _coconut_data_fields_F(_coconut.NamedTuple("F", [("free", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_N_0, _coconut_typevar_A_0]):  #21 (line in Coconut source)
        __slots__ = ()  #21 (line in Coconut source)
class F(_coconut_union_Var[_coconut_typevar_N_0, _coconut_typevar_A_0], _coconut_data_fields_F[_coconut_typevar_N_0, _coconut_typevar_A_0], _coconut.union_variant, Monadic[_coconut_typevar_A_0]):  #21 (line in Coconut source)
    __slots__ = ()  #21 (line in Coconut source)
    _coconut_is_data = True  #21 (line in Coconut source)
    __match_args__ = ('free',)  #21 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #21 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #21 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #21 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #21 (line in Coconut source)
    def __eq__(self, other):  #21 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #21 (line in Coconut source)
    def __hash__(self):  #21 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #21 (line in Coconut source)
    if not TYPE_CHECKING:  #21 (line in Coconut source)
        free: _coconut_typevar_A_0  #21 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #21 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #21 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #21 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #21 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #21 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #21 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (free,) = _coconut.data_field_getters(1)  #21 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #21 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #21 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #21 (line in Coconut source)
        __iter_getitem__ = None  #21 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('free',))  #21 (line in Coconut source)

if TYPE_CHECKING:  #16 (line in Coconut source)
    Var: _coconut.typing.TypeAlias = _coconut.typing.Union[B[_coconut_typevar_N_0, _coconut_typevar_A_0], F[_coconut_typevar_N_0, _coconut_typevar_A_0]]  #16 (line in Coconut source)
else:  #16 (line in Coconut source)
    _coconut_union_Var.__union_variants__ = (B, F)  #16 (line in Coconut source)
    _coconut_union_Var.__union__ = _coconut_union_Var  #16 (line in Coconut source)
    Var = _coconut_union_Var  #16 (line in Coconut source)

if TYPE_CHECKING:  #63 (line in Coconut source)
    _coconut_typevar_N_1 = _coconut.typing.TypeVar("_coconut_typevar_N_1", infer_variance=True)  #63 (line in Coconut source)
    _coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #63 (line in Coconut source)
    _coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #63 (line in Coconut source)
    @_coconut_tco  #63 (line in Coconut source)
    def unvar(on_bound: _coconut.typing.Callable[[_coconut_typevar_N_1], _coconut_typevar_R_0], on_free: _coconut.typing.Callable[[_coconut_typevar_A_1], _coconut_typevar_R_0], v: Var[_coconut_typevar_N_1, _coconut_typevar_A_1]) -> _coconut_typevar_R_0:  #63 (line in Coconut source)
        """
    unvar :: (b -> r) -> (a -> r) -> Var b a -> r
    """  #63 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_5() -> None:  #63 (line in Coconut source)
            if _coconut.isinstance(v, B) or _coconut.isinstance(v, F):  #63 (line in Coconut source)
                pass  #63 (line in Coconut source)
            else:  #63 (line in Coconut source)
                _coconut.match_must_be_total(v)  #63 (line in Coconut source)
        if _coconut.isinstance(v, B):  #68 (line in Coconut source)
            b = v.bound  #68 (line in Coconut source)
            return on_bound(b)  #68 (line in Coconut source)
        if _coconut.isinstance(v, F):  #69 (line in Coconut source)
            a = v.free  #69 (line in Coconut source)
            return on_free(a)  #69 (line in Coconut source)


        # optics for each kind
        raise _coconut.NotImplementedError  #63 (line in Coconut source)
else:  #63 (line in Coconut source)
    @_coconut_tco  #63 (line in Coconut source)
    @_coconut_match_params('3 on_bound, on_free, v')  #63 (line in Coconut source)
    def unvar(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #63 (line in Coconut source)
        """
    unvar :: (b -> r) -> (a -> r) -> Var b a -> r
    """  #63 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #63 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #63 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #63 (line in Coconut source)
        if not _coconut_match_check_7:  #68 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("on_bound" not in _coconut_match_kwargs):  #68 (line in Coconut source)
                _coconut_match_set_name_on_bound = _coconut_match_args[0]  #68 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[2]  #68 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_29, B):  #68 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_data_fields(_coconut_match_temp_29, B, 'B', 1)  #68 (line in Coconut source)
                    if _coconut_match_temp_30 is not None:  #68 (line in Coconut source)
                        _coconut_match_set_name_b = _coconut_match_temp_30[0]  #68 (line in Coconut source)
                        if not _coconut_match_kwargs:  #68 (line in Coconut source)
                            _coconut_match_check_7 = True  #68 (line in Coconut source)
            if _coconut_match_check_7:  #68 (line in Coconut source)
                on_bound = _coconut_match_set_name_on_bound  #68 (line in Coconut source)
                b = _coconut_match_set_name_b  #68 (line in Coconut source)

                return _coconut_tail_call_of(on_bound)(b)  #68 (line in Coconut source)

        if not _coconut_match_check_7:  #69 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("on_free" not in _coconut_match_kwargs):  #69 (line in Coconut source)
                _coconut_match_set_name_on_free = _coconut_match_args[1]  #69 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[2]  #69 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_31, F):  #69 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_data_fields(_coconut_match_temp_31, F, 'F', 1)  #69 (line in Coconut source)
                    if _coconut_match_temp_32 is not None:  #69 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_32[0]  #69 (line in Coconut source)
                        if not _coconut_match_kwargs:  #69 (line in Coconut source)
                            _coconut_match_check_7 = True  #69 (line in Coconut source)
            if _coconut_match_check_7:  #69 (line in Coconut source)
                on_free = _coconut_match_set_name_on_free  #69 (line in Coconut source)
                a = _coconut_match_set_name_a  #69 (line in Coconut source)

                return _coconut_tail_call_of(on_free)(a)  #69 (line in Coconut source)




        if _coconut_match_check_7 is False:  #63 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def unvar[N, A, R]', _coconut_match_args, _coconut_match_kwargs)  #63 (line in Coconut source)




_B: Prism = prism_(B, _coconut_lambda_partial(unvar, Just, lambda _: nothing))  #73 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #73 (line in Coconut source)
_F: Prism = prism_(F, _coconut_lambda_partial(unvar, lambda _: nothing, Just))  #74 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #74 (line in Coconut source)


__all__ = [  #77 (line in Coconut source)
    "Var",  #78 (line in Coconut source)
    "B",  #79 (line in Coconut source)
    "F",  #80 (line in Coconut source)
    "unvar",  #81 (line in Coconut source)
    "_B",  #82 (line in Coconut source)
    "_F"]  #83 (line in Coconut source)
